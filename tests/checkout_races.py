"""Run competing commerce commands on independent connections to a disposable SQLite file."""
import sqlite3
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from tempfile import TemporaryDirectory
from threading import Barrier
from uuid import uuid4

import django
from django.conf import settings
from django.core.management import call_command
from django.db import connection, connections
from django.test import Client
from django.test.utils import override_settings, setup_test_environment


@override_settings(ALLOWED_HOSTS=["testserver"])
def exercise_locked_retry():
    from commerce.catalogue.models import Variant
    from commerce.orders.models import CheckoutAttempt, Order
    from commerce.orders.services import CONTACTS, DESTINATIONS

    client = Client()
    variant = Variant.objects.first()
    client.post(f"/bag/{variant.pk}/add/", {"quantity": 1})
    token = client.get("/checkout/").context["token"]
    data = {"review": token, "contact": CONTACTS[0], "destination": DESTINATIONS[0], "outcome": "approved"}
    # Shorten just this connection's lock wait to exercise a real SQLite timeout.
    with connection.cursor() as cursor:
        cursor.execute("PRAGMA busy_timeout = 75")
    blocker = sqlite3.connect(connection.settings_dict["NAME"])
    try:
        blocker.execute("BEGIN IMMEDIATE")
        response = client.post("/checkout/", data)
        assert response.status_code == 503 and response.context["token"] == token
        assert not Order.objects.exists() and not CheckoutAttempt.objects.exists()
    finally:
        blocker.close()
    assert client.post("/checkout/", data).status_code == 302
    assert Order.objects.count() == 1


@override_settings(ALLOWED_HOSTS=["testserver"])
def exercise_read_contention():
    client = Client(raise_request_exception=False)
    blocker = sqlite3.connect(connection.settings_dict["NAME"])
    with connection.cursor() as cursor:
        cursor.execute("PRAGMA busy_timeout = 75")
    try:
        blocker.execute("BEGIN EXCLUSIVE")
        for path in ("/shop/", "/checkout/", "/studio/login/"):
            response = client.get(path)
            assert response.status_code == 503, (path, response.status_code)
            assert response["Retry-After"] == "2" and "no-store" in response["Cache-Control"]
    finally:
        blocker.close()
    assert client.get("/shop/").status_code == 200


@override_settings(ALLOWED_HOSTS=["testserver"])
def exercise_repricing():
    from commerce.catalogue.models import Variant
    from commerce.orders.models import Cart
    from commerce.orders.services import change_bag, quote

    variant = Variant.objects.get(product__slug="nocturne", size_ml=50)
    Variant.objects.filter(pk=variant.pk).update(stock=4, price_cents=12500)
    change_bag("pricing", variant.pk, "add", 1)
    cart = Cart.objects.get(session_key="pricing")
    writer = sqlite3.connect(connection.settings_dict["NAME"])

    def switch(currency, fee, price):
        with writer:
            writer.execute("UPDATE branding_storeconfig SET currency=?,shipping_cents=?,revision=revision+1",
                           (currency, fee))
            writer.execute("UPDATE catalogue_variant SET price_cents=?", (price,))

    def interleave(execute, sql, params, many, context):
        # A second connection commits a complete currency switch at the next read.
        if sql.lstrip().startswith("SELECT") and trigger in sql and 'FROM "catalogue_variant"' not in sql:
            switch("EUR", 750, 4550)
        return execute(sql, params, many, context)

    try:
        trigger = 'FROM "orders_cartline"'
        switch("USD", 1000, 12500)
        with connection.execute_wrapper(interleave):
            bag = quote(cart)
        assert (bag.currency, bag.shipping_cents, bag.items[0].price) == ("EUR", 750, 4550), bag
        trigger = 'FROM "branding_storeconfig"'
        for path in ("/shop/?q=nocturne", "/fragrances/nocturne/"):
            switch("USD", 1000, 12500)
            with connection.execute_wrapper(interleave):
                body = Client().get(path).content
            assert b"USD 125.00" in body or b"EUR 45.50" in body, path
    finally:
        writer.close()


def exercise():
    from commerce.catalogue.models import Variant
    from commerce.orders.models import Cart, Order, StockAdjustment
    from commerce.orders.services import CONTACTS, DESTINATIONS, CommerceError, Submission, change_bag, quote, submit

    v = Variant.objects.first()
    for same_cart, same_key in ((False, False), (True, False), (True, True)):
        initial = 2 if same_cart else 1
        Variant.objects.filter(pk=v.pk).update(stock=initial)
        commands = []
        owners = [uuid4().hex, uuid4().hex]
        if same_cart:
            owners[1] = owners[0]
        for owner in dict.fromkeys(owners):
            change_bag(owner, v.pk, "add", 1)
        for owner in owners:
            cart = Cart.objects.get(session_key=owner, closed=False)
            key = commands[0].key if same_key and commands else uuid4()
            commands.append(Submission(cart.pk, key, quote(cart).digest, CONTACTS[0], DESTINATIONS[0], "approved"))
        gate = Barrier(2)

        def worker(args):
            try:
                gate.wait(timeout=5)
                return submit(*args).pk
            except CommerceError:
                return None
            finally:
                connections.close_all()

        orders_before = Order.objects.count()
        sales_before = StockAdjustment.objects.filter(reason="sale").count()
        with ThreadPoolExecutor(max_workers=2) as pool:
            outcomes = list(pool.map(worker, zip(owners, commands)))
        assert len(set(x for x in outcomes if x is not None)) == 1
        assert outcomes.count(None) == (0 if same_key else 1)
        assert Order.objects.count() == orders_before + 1
        assert StockAdjustment.objects.filter(reason="sale").count() == sales_before + 1
        assert Variant.objects.get(pk=v.pk).stock == initial - 1


@override_settings(ALLOWED_HOSTS=["testserver"])
def studio_races():
    from django.contrib.auth.models import User
    from commerce.catalogue.models import Variant
    from commerce.orders.models import Order, StockAdjustment

    operator = User.objects.create_user("operator", is_superuser=True)
    clients = [Client(), Client()]
    for client in clients:
        client.force_login(operator)

    def race(url, submissions):
        gate = Barrier(2)

        def worker(pair):
            client, data = pair
            try:
                gate.wait(timeout=5)
                return client.post(url, data).status_code
            finally:
                connections.close_all()

        with ThreadPoolExecutor(max_workers=2) as pool:
            statuses = list(pool.map(worker, zip(clients, submissions)))
        assert sorted(statuses) == [302, 409], statuses

    order = Order.objects.latest("pk")
    line = order.orderline_set.get()
    variant = line.variant
    starting_stock = variant.stock
    cancel = {"expected": "confirmed", "target": "cancelled", "confirm": "on"}
    race(f"/studio/orders/{order.reference}/", [cancel, cancel])
    variant.refresh_from_db()
    assert variant.stock == starting_stock + line.quantity
    assert StockAdjustment.objects.filter(line=line, reason="return").count() == 1
    assert order.ordertransition_set.filter(current="cancelled").count() == 1

    inventory = f"/studio/inventory/{variant.pk}/"
    revision = clients[0].get(inventory).context["form"]["revision"].value()
    edit = {"revision": revision, "delta": 2, "note": "Stock count"}
    race(inventory, [edit, edit])
    assert Variant.objects.get(pk=variant.pk).stock == variant.stock + 2
    assert StockAdjustment.objects.filter(variant=variant, reason="correction").count() == 1

    prices = f"/studio/products/{variant.product_id}/variants/{variant.pk}/"
    revision = clients[0].get(prices).context["form"]["revision"].value()
    data = {"revision": revision, "sku": variant.sku, "active": "on"}
    race(prices, [dict(data, price="105"), dict(data, price="115")])
    variant.refresh_from_db()
    assert variant.price_cents in (10500, 11500)

    shipping = "/studio/settings/shipping/"
    revision = clients[0].get(shipping).context["form"]["revision"].value()
    race(shipping, [{"revision": revision, "shipping": fee} for fee in ("8.75", "9.25")])
    from commerce.branding.models import StoreConfig
    assert StoreConfig.objects.get().shipping_cents in (875, 925)


if __name__ == "__main__":
    with TemporaryDirectory() as scratch:
        settings.DATABASES["default"]["NAME"] = Path(scratch) / "race.sqlite3"
        django.setup()
        setup_test_environment()
        call_command("migrate", verbosity=0)
        call_command("seed_catalogue", verbosity=0)
        try:
            exercise_locked_retry()
            exercise()
            studio_races()
            exercise_read_contention()
            exercise_repricing()
        finally:
            connections.close_all()

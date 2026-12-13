"""Protect historical rows even when an ORM bulk operation bypasses model methods."""
from django.db import migrations


def reject_trigger(table, action):
    name = f"{table}_reject_{action.lower()}"
    return migrations.RunSQL(
        f"CREATE TRIGGER {name} BEFORE {action} ON {table} "
        "BEGIN SELECT RAISE(ABORT, 'immutable commerce history'); END",
        f"DROP TRIGGER {name}",
    )


class Migration(migrations.Migration):
    dependencies = [("orders", "0001_initial")]
    operations = [
        reject_trigger(table, action)
        for table in ("orders_stockadjustment", "orders_orderline", "orders_ordertransition")
        for action in ("UPDATE", "DELETE")
    ] + [
        migrations.RunSQL(
            "CREATE TRIGGER stock_line_variant BEFORE INSERT ON orders_stockadjustment "
            "WHEN NEW.line_id IS NOT NULL AND NEW.variant_id != "
            "(SELECT variant_id FROM orders_orderline WHERE id = NEW.line_id) "
            "BEGIN SELECT RAISE(ABORT, 'wrong stock variant'); END",
            "DROP TRIGGER stock_line_variant",
        )
    ]

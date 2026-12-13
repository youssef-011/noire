from django.contrib.staticfiles.management.commands.runserver import Command as StaticServer
from django.core.management.base import CommandError


class Command(StaticServer):
    def inner_run(self, *args, **options):
        if self.addr not in {"127.0.0.1", "::1"}:
            raise CommandError("Bind the development server to a numeric loopback address.")
        # Serve reviewed local static assets with DEBUG disabled.
        options["insecure_serving"] = True
        super().inner_run(*args, **options)

import sqlite3

from django.db import OperationalError
from django.http import HttpResponse
from django.utils.cache import add_never_cache_headers
from django.utils.deprecation import MiddlewareMixin


class DatabaseBusy(MiddlewareMixin):
    """Last resort when even the views' normal retry pages cannot read SQLite."""

    def process_exception(self, request, exception):
        code = getattr(exception.__cause__, "sqlite_errorcode", 0)
        if not isinstance(exception, OperationalError) or (code & 0xff) not in (
            sqlite3.SQLITE_BUSY, sqlite3.SQLITE_LOCKED,
        ):
            return None
        response = HttpResponse(
            "The store is temporarily busy. Return to the previous page and retry in a moment.",
            status=503, content_type="text/plain",
        )
        response["Retry-After"] = "2"
        add_never_cache_headers(response)
        return response

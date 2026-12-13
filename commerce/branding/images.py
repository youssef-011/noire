"""Bounded, non-interlaced RGB/RGBA PNG uploads. Never serve the submitted file."""
import re
from struct import pack, unpack
import zlib

from django.core.exceptions import ValidationError
from django.core.files.uploadedfile import UploadedFile
from django.http import HttpResponse

SIGNATURE = b"\x89PNG\r\n\x1a\n"
LIMITS = {"logo": (1600, 800, 2), "favicon": (512, 512, 1), "hero": (2400, 1350, 8)}


def bound_uploads(get_response):
    """Reject oversized multipart bodies before CSRF parsing can spool them to disk."""
    def middleware(request):
        if request.content_type == "multipart/form-data":
            length = request.META.get("CONTENT_LENGTH", "")
            if not length or not length.isascii() or not length.isdecimal():
                return HttpResponse(status=400)
            if len(length) > 10 or int(length) > 9 * 1024**2:
                return HttpResponse("Upload too large. Use a smaller PNG.", status=413, content_type="text/plain")
        return get_response(request)
    return middleware


def chunk(kind: bytes, data: bytes) -> bytes:
    return pack(">I", len(data)) + kind + data + pack(">I", zlib.crc32(kind + data))


def sanitize_png(upload: UploadedFile, slot: str) -> bytes:
    width_limit, height_limit, mib = LIMITS[slot]
    limit = mib * 1024**2
    if not upload.name or not upload.name.lower().endswith(".png") or upload.content_type != "image/png":
        raise ValidationError("Choose a PNG file.")
    if not upload.size or upload.size > limit:
        raise ValidationError(f"Choose a file up to {mib} MiB.")
    raw = upload.read(limit + 1)
    invalid = ValidationError("Use a valid, non-interlaced 8-bit RGB or RGBA PNG.")
    if len(raw) != upload.size or not raw.startswith(SIGNATURE):
        raise invalid
    offset = len(SIGNATURE)
    stream = bytearray()
    header = b""
    stride = height = 0
    # Limit both chunk count and decompressed bytes. Discard ancillary metadata.
    for _ in range(4096):
        if offset + 12 > len(raw):
            raise invalid
        size, kind = unpack(">I4s", raw[offset:offset + 8])
        end = offset + 8 + size
        if end + 4 > len(raw) or zlib.crc32(raw[offset + 4:end]) != int.from_bytes(raw[end:end + 4], "big"):
            raise invalid
        data = raw[offset + 8:end]
        offset = end + 4
        if not header:
            if kind != b"IHDR" or size != 13:
                raise invalid
            w, h, depth, mode, compression, filtering, interlace = unpack(">IIBBBBB", data)
            if depth != 8 or mode not in (2, 6) or compression or filtering or interlace:
                raise invalid
            if not (1 <= w <= width_limit and 1 <= h <= height_limit):
                raise ValidationError(f"Maximum dimensions are {width_limit} × {height_limit} px.")
            if slot == "favicon" and (w != h or w < 16):
                raise ValidationError("Use a square icon of at least 16 px.")
            if slot == "hero" and w * 9 != h * 16:
                raise ValidationError("Crop the hero to 16:9.")
            header, height, stride = data, h, 1 + w * (3 if mode == 2 else 4)
        elif kind == b"IDAT":
            stream.extend(data)
        elif kind == b"IEND":
            if size or offset != len(raw) or not stream:
                raise invalid
            break
        elif not re.fullmatch(b"[a-z][A-Za-z]{3}", kind) or kind in (b"acTL", b"tRNS"):
            raise invalid
    else:
        raise invalid

    decoder = zlib.decompressobj()
    expected = stride * height
    try:
        rows = decoder.decompress(stream, expected + 1)
    except zlib.error as error:
        raise invalid from error
    if len(rows) != expected or not decoder.eof or decoder.unused_data or any(f > 4 for f in rows[::stride]):
        raise invalid
    return SIGNATURE + chunk(b"IHDR", header) + chunk(b"IDAT", zlib.compress(rows)) + chunk(b"IEND", b"")

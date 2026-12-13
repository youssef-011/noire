"""Shared catalogue of local stills. Neither filenames nor paths come from requests."""
from dataclasses import dataclass
from functools import lru_cache
from hashlib import sha256
import json
from pathlib import Path

HOUSE = "NOIRÉ"
# Product masters use 4:5; collection still lifes retain their landscape framing.
SLOTS = {
    "products": {
        "nocturne": "in amber glass with a black cap and ivory label, resting on dark stone",
        "obsidian": "with smoked glass",
        "rouge-minuit": "with a muted garnet accent",
        "cafe-noir": "in a warm umber setting",
        "santal-prive": "in warm amber light against textured wood",
        "ambre-eternel": "in soft amber light",
        "cuir-noble": "against a smoked taupe setting",
        "encens": "in a dark setting",
        "laube": "in soft morning light",
        "bois-secret": "with a muted green accent",
        "velours": "against burgundy fabric",
        "riviera": "in a mineral blue-grey setting",
    },
    "collections": {
        "after-dark": "arranged in a shadowed still life",
        "private-rituals": "in a quiet still life",
        "between-light-and-silence": "in soft daylight",
    },
}
MASTERS = {"products": (1600, 2000), "collections": (1800, 1013)}
# Top of the 1600 px Shop square in the portrait master. Keep the cap and base in frame.
SHOP_CROP_TOP = {"nocturne": 88}
NAMES = {
    f"{slug}-{'4x5' if group == 'products' else '16x9'}.jpg": (group, slug)
    for group, slots in SLOTS.items() for slug in slots
}


@dataclass(frozen=True)
class Slot:
    group: str
    widths: tuple[int, ...]
    sizes: str
    square: bool = False

    def height(self, width):
        master_width, master_height = MASTERS[self.group]
        return width if self.square else round(width * master_height / master_width)


# Shop uses a square crop; detail retains its portrait, chapter its landscape.
SIZES = {
    "shop": Slot("products", (320, 640, 1200), "(max-width: 900px) 45vw, 22vw", square=True),
    "detail": Slot("products", (480, 960, 1600), "(max-width: 600px) 90vw, 42vw"),
    "chapter": Slot("collections", (480, 960, 1800), "(max-width: 600px) 90vw, 30vw"),
}


def renditions(group):
    for placement, spec in SIZES.items():
        if spec.group == group:
            for width in spec.widths:
                yield f"{placement}-{width}.jpg", width, spec.height(width)


def safe_directory(root, group, slug):
    directory = root / group / slug
    if any(p.is_symlink() or p.is_junction() for p in (root, root / group, directory)):
        raise ValueError("Linked catalogue folders are not supported.")
    return directory


def read_index(directory):
    path = directory / "index.json"
    if path.is_symlink() or not path.is_file() or path.stat().st_size > 2048:
        return {}
    data = json.loads(path.read_text(encoding="ascii"))
    return data if isinstance(data, dict) else {}


@lru_cache(maxsize=128)
def _digest(path, modified, size):
    # A changed stat key invalidates the verification without hashing on every request.
    return sha256(path.read_bytes()).hexdigest()


def asset(root, placement, slug, name):
    spec = SIZES[placement]
    appearance = SLOTS[spec.group].get(slug)
    if not appearance:
        return None
    sources = []
    try:
        directory = safe_directory(root, spec.group, slug)
        hashes = read_index(directory)
        if not hashes:
            return None
        for width in spec.widths:
            filename = f"{placement}-{width}.jpg"
            path = directory / filename
            if path.is_symlink() or not path.is_file():
                continue
            stat = path.stat()
            if not 0 < stat.st_size <= 16 * 1024**2:
                continue
            digest = _digest(path, stat.st_mtime_ns, stat.st_size)
            if digest == hashes.get(filename):
                sources.append((width, f"catalogue/{spec.group}/{slug}/{filename}", digest[:16]))
    except (OSError, ValueError):
        return None
    if not sources:
        return None
    alt = (f"Four fictional {HOUSE} {name} fragrance concepts {appearance}." if spec.group == "collections"
           else f"{HOUSE} {name} fictional fragrance bottle {appearance}.")
    width = sources[-1][0]
    return {"sources": sources, "sizes": spec.sizes, "width": width,
            "height": spec.height(width), "alt": alt}

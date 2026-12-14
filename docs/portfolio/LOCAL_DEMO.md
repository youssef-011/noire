# C01 · Local demonstration guide

This guide runs NOIRÉ as a fictional **loopback-only** store. Use only synthetic contact choices and a disposable SQLite database for hands-on orders or Studio edits. No payment is collected or shipment sent. The portfolio branch includes reviewed responsive photographs and the hero. Font binaries, credentials and databases remain excluded.

## Prerequisites

- Windows with a local `D:` drive, 64-bit Python 3.14.7 (`py -3.14 --version`), and PowerShell. The verified baseline is documented in [A01](../architecture/A01_ARCHITECTURE.md).
- A clone at `C:\Users\<you>\Projects\NOIRE`, or another path you use consistently. The commands below assume you are in the repository root.
- Network access to install the five hash-pinned packages on a fresh machine, or already-verified local wheels. C01 did **not** download or install packages.
- Optional: the two approved local font binaries and their paired notices, as recorded in the [font inventory](../../assets/brand/fonts/README.md). They remain outside Git. Bundled photography needs no import step. Replacement photography requires source rights and the masters specified in the [asset manifest](../design/ASSET_MANIFEST.md).

## First run on a disposable database

The commands below create `D:\NOIRE\dev\portfolio-demo\demo.sqlite3`. They stop if that database already exists, so they will not reset an earlier demonstration. Run them in one PowerShell session from the NOIRE repository root. They do **not** target the original `D:\NOIRE\dev\data\noire.sqlite3`.

```powershell
Set-Location "$HOME\Projects\NOIRE"
py -3.14 -m venv D:\NOIRE\dev\venv
$python = 'D:\NOIRE\dev\venv\Scripts\python.exe'
& $python -m pip install --only-binary=:all: --require-hashes -r requirements-dev.lock

$demoDir = 'D:\NOIRE\dev\portfolio-demo'
$demoDb = Join-Path $demoDir 'demo.sqlite3'
New-Item -ItemType Directory -Force -Path $demoDir | Out-Null
if (Test-Path -LiteralPath $demoDb) { throw 'The demo database exists. Use the restart instructions instead of resetting it.' }
@"
from config.settings import *  # Local demo override, outside the repository.
from pathlib import Path
DATABASES = {"default": {"ENGINE": "django.db.backends.sqlite3",
                         "NAME": Path(r"D:\NOIRE\dev\portfolio-demo\demo.sqlite3"),
                         "OPTIONS": {"timeout": 5, "transaction_mode": "IMMEDIATE"}}}
"@ | Set-Content -LiteralPath (Join-Path $demoDir 'portfolio_settings.py') -Encoding utf8
$env:PYTHONPATH = $demoDir
$env:NOIRE_SECRET_KEY = (& $python -c "import secrets; print(secrets.token_urlsafe(48))")
& $python manage.py migrate --settings=portfolio_settings
& $python manage.py seed_catalogue --settings=portfolio_settings
& $python manage.py createsuperuser --settings=portfolio_settings
& $python manage.py runserver 127.0.0.1:8000 --settings=portfolio_settings
```

`createsuperuser` asks for a local username and password interactively. Enter the password only in that terminal; never place it in a command, screenshot, README, or chat. The catalogue seed creates three collections, twelve products and twenty-four variants with fictional prices and stock. Running it again adds missing fixture records without overwriting existing operational edits. The custom development command rejects non-loopback binds.

The script above is an **example for a fresh local installation**. If the venv already exists, reuse it rather than recreating it. The screenshot gallery in the private Q02 review folder was captured from a separate disposable database and is not part of this setup.

## Repeat start and shutdown

After the first run, open a new PowerShell session and reuse the same `portfolio_settings.py` and database. Supply `NOIRE_SECRET_KEY` privately in the environment. A newly generated value is acceptable for a disposable demonstration but signs out existing browser sessions; it does not remove users or orders. Keep any persistent key in a private mechanism outside Git.

```powershell
Set-Location "$HOME\Projects\NOIRE"
$python = 'D:\NOIRE\dev\venv\Scripts\python.exe'
$env:PYTHONPATH = 'D:\NOIRE\dev\portfolio-demo'
$env:NOIRE_SECRET_KEY = (& $python -c "import secrets; print(secrets.token_urlsafe(48))")
& $python manage.py runserver 127.0.0.1:8000 --settings=portfolio_settings
```

Open <http://127.0.0.1:8000/>. Stop with **Ctrl+C**. The disposable database remains on disk. Do not expose this HTTP development server beyond loopback.

## Demonstration walkthrough

1. **Discover:** Open Home, follow a collection chapter, then visit [Shop](http://127.0.0.1:8000/shop/). Search by a fragrance name or note, combine collection and family filters, clear them, and visit page two. Open [Nocturne](http://127.0.0.1:8000/fragrances/nocturne/) and compare 50 ml and 100 ml variants. The imagery describes a fictional concept; the photograph still shows a 50 ml label when 100 ml is selected.
2. **Build a bag:** Add a stocked variant and adjust its quantity in [Bag](http://127.0.0.1:8000/bag/). Totals come from the server's current prices and flat shipping setting. Adding to the bag does not reserve stock.
3. **Simulate checkout:** Continue to [Checkout](http://127.0.0.1:8000/checkout/). Choose only the preset `example.invalid` contact and demo destination. Try a simulated decline to see the bag remain editable, then approve a demo order. The private receipt is available only in that browser session. No card details are requested or transmitted.
4. **Operate the store:** Sign in at [Studio](http://127.0.0.1:8000/studio/) with the local administrator created above. Inspect the catalogue and collections, then open the new order. Move it to Processing and then Cancelled to verify one stock restoration in Inventory. Use a reasoned +1/−1 correction if demonstrating the adjustment ledger; do this only on the disposable database.
5. **Inspect white-label controls:** Open Brand & Store settings for Identity, Homepage, Contact & policies, Shipping, and Currency. The isolated Aster House regression demonstrates that a second fictional identity can change supported settings while preserving prior order snapshots. Do not change a reviewer's existing business database for this demonstration.

## Optional local photography

A fresh clone works with text/image fallbacks. To reproduce the reviewed visual presentation, the owner must separately provide approved fonts, the decorative hero, and correctly named JPEG masters. Their absence is intentional; the assets are excluded from Git pending redistribution review. **Do not download, scrape, or invent replacement product images.**

The [asset manifest](../design/ASSET_MANIFEST.md) specifies the 15 allowed filenames, product 1600 × 2000 and collection 1800 × 1013 dimensions, provenance, and rights boundary. Place **only missing, approved JPEG masters** in a local inbox outside the repository, then run:

```powershell
$python = 'D:\NOIRE\dev\venv\Scripts\python.exe'
$inbox = 'D:\NOIRE\dev\photo-inbox'
& $python -m storefront.import_photos $inbox --check
if ($LASTEXITCODE -ne 0) { throw 'Photo validation failed; no assets were published.' }
& $python -m storefront.import_photos $inbox
```

The importer validates and generates responsive local derivatives; it does not use Django, a database, or the network. Existing slots are protected. Do not use `--replace` without an intentional, reviewed replacement. The homepage decorative hero is separate from the importer. C04 authorizes only the inventoried existing imagery and presentation media; future replacements require their own publication review.

## Local verification

The existing photography tests read a JPEG at the decorative hero path. The C04 checkout includes that approved hero; hosted CI instead supplies a separate disposable synthetic fixture as documented in [CI](CI_PROPOSAL.md). Do not infer image redistribution permission from the tests. Use the same interpreter and a random session secret. Django's test command creates an isolated test database; do not run destructive experiments on the original operational database.

```powershell
$python = 'D:\NOIRE\dev\venv\Scripts\python.exe'
$env:NOIRE_SECRET_KEY = (& $python -c "import secrets; print(secrets.token_urlsafe(48))")
& $python manage.py check
& $python manage.py test
& 'D:\NOIRE\dev\venv\Scripts\ty.exe' check commerce/orders/domain.py
& $python -m pip check
```

The [Q02 audit](../qa/Q02_FINAL_ACCEPTANCE.md) reports 41 passing tests, the disposable browser journeys, database restoration, image integrity, and remaining manual checks. `manage.py check --deploy` still warns about HTTPS/HSTS and secure cookies because the supported demonstration uses local HTTP. The process-local login throttle, SQLite/single-process topology, and pending security/accessibility/rights checks are **not** public-deployment acceptance.

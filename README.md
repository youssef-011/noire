# NOIRÉ — Maison de Parfum

> An invisible signature.

NOIRÉ is a commercially reusable e-commerce software platform demonstrated through a fictional luxury fragrance house. The project aims to pair a distinctive digital flagship with product discovery, commerce operations, administration, and white-label customization; it is not a generic academic storefront.

## Status

F00 is accepted; B01 identity and B02 product concepts are owner-approved and closed. B03 packaging concepts remain preserved, while further packaging visualization and 3D work are deferred. The Nocturne 3D master is a technically functional, visually rejected proof of concept. [P01 Product Strategy](docs/product/P01_PRODUCT_STRATEGY.md) first-release scope is approved; [D01 UX strategy](docs/design/D01_EXPERIENCE_MAP.md), the D02 implementation baseline, A01 local architecture, and E01 foundation are accepted. See [the phase plan](PLAN.md) for current status. GitHub version control is established at youssef-011/noire on main.

## Demonstration scope

The house, products, and proposed scent notes are fictional. The local storefront uses curated AI-generated product and collection imagery for demonstration; [the asset manifest](docs/design/ASSET_MANIFEST.md) records its provenance and pending visual and redistribution review. The image files remain outside Git. Disclose the demonstration wherever a visitor could mistake it for a real offer. Do not invent final prices, formulas, stock, origins, safety statements, or commercial claims. Trademark and domain availability have not been verified.

See [the brand foundation](docs/brand/BRAND_FOUNDATION.md), [the design brief](DESIGN.md), [the phase plan](PLAN.md), and [the S00 skills audit](docs/research/SKILLS_SETUP.md).

## Local engineering foundation

Use 64-bit Python 3.14.7 on Windows. From the repository root, run these PowerShell commands for a fresh development environment. On subsequent starts, use the existing environment and supply its session secret through the environment. A new secret invalidates existing signed sessions. The local font prerequisites and paired notices are listed in [the font inventory](assets/brand/fonts/README.md).

```powershell
python -m venv D:/NOIRE/dev/venv
$python = 'D:/NOIRE/dev/venv/Scripts/python.exe'
& $python -m pip install --only-binary=:all: --require-hashes -r requirements-dev.lock
New-Item -ItemType Directory -Force D:/NOIRE/dev/data | Out-Null
$env:NOIRE_SECRET_KEY = (& $python -c "import secrets; print(secrets.token_urlsafe(48))")
& $python manage.py migrate
& $python manage.py seed_catalogue
& $python manage.py runserver 127.0.0.1:8000
```

The seed uses the catalogue and prototype prices. Opening balances of eight 50 ml units and four 100 ml units per fragrance are synthetic fixtures. Repeat imports preserve operational edits. Run `manage.py check` and `manage.py test` with the same interpreter and environment. Run `D:/NOIRE/dev/venv/Scripts/ty.exe check commerce/orders/domain.py` for the typed pricing domain.


## Local storefront and Studio

Open `/` for the storefront, `/shop/` for catalogue search and `/studio/` for store administration. Product sizes have shareable URLs, for example `/fragrances/nocturne/?size=100`.

### Guest demo orders

For an existing installation, run `& $python manage.py migrate` before starting the updated server. E03 adds synthetic delivery records and protects saved order prices. E04 adds display ordering and stock correction notes. E05 adds store settings and local brand images. The existing catalogue needs no reseeding.

Choose a size and quantity, then use `/bag/` and `/checkout/`. Contact and delivery options are fictional presets. A simulated decline preserves the bag. Approval creates a confirmed order in Studio and reduces stock in the active database. The receipt URL works only in the originating session. There is no payment processor or fulfillment integration.

The signed checkout review lasts one hour. Changes to items, prices, shipping, currency or availability require review. Retrying an identical submission returns its recorded outcome. A busy database returns HTTP 503 with the original review for retry. Run `& $python manage.py test` to exercise these flows and the independent SQLite races on disposable databases.

### Studio operations

For initial local administrator setup, use a second PowerShell window at the repository root. Use the same virtual environment and set the required environment secret as described above. Run the interactive command below, choose your own username and strong password, and leave the optional email blank. The account is stored only in this local database.

```powershell
& D:/NOIRE/dev/venv/Scripts/python.exe manage.py createsuperuser
```

Studio accepts active superusers or active staff explicitly assigned to the **Studio administrators** group. Sign-in is limited to five attempts per peer address per five-minute window in the single local process. Sign-out requires a CSRF-protected form submission. Keep the local server bound to loopback.

- **Products and collections.** Create or edit listings, assign collection membership and set display order. Lower numbers appear first. Codes, URL slugs and bottle sizes stay fixed after creation. Edit each SKU and price separately. Hide a product or retire a size to preserve its history.
- **Inventory.** New sizes start at zero. Enter a signed quantity change and reason. Check the variant history for the operator, timestamp, sales and returns. Reload a conflicting record and reconcile your draft before resubmitting.
- **Orders.** Filter by status, open the reference, select the next status and confirm. Checkout confirms orders. Studio advances Confirmed → Processing → Shipped → Delivered. Pending, Confirmed and Processing may move to Cancelled. Cancellation returns only recorded sale quantities, including retired sizes. Delivered and Cancelled are final.

### Brand and store settings

Sign in and open `/studio/settings/`. Each panel saves independently for this one business. A stale save requires reloading current values and reconciling the draft. Re-select files after validation errors.

- **Identity and homepage.** Set the name, six semantic colors, local Cormorant Garamond or Manrope, copy and imagery. Text, accent and focus colors need at least 4.5:1 against the surface. Check the preview before saving. Studio controls retain Manrope.
- **Images.** Use non-interlaced, 8-bit RGB or RGBA PNG. Logo up to 1600 × 800 (2 MiB), square favicon 16–512 px (1 MiB), 16:9 hero up to 2400 × 1350 (8 MiB). Validated images are re-encoded and stored in SQLite. Removing an override restores the text wordmark or the bundled NOIRÉ assets where applicable. Renaming the store hides the bundled icon and photograph.
- **Contact and policies.** Enter fictional email, HTTPS Instagram or Pinterest profile links and plain-text demo shipping, returns and privacy terms. The footer links to `/information/` when details exist.
- **Shipping and currency.** Edit the flat fee separately or switch among USD, EUR and GBP by entering a new fee and all variant prices, including retired sizes. Confirm to apply them together without automatic conversion. Open bags use current prices. Changed checkout reviews require reconfirmation. Recorded orders retain their original amounts and currency.

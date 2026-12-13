# NOIRÉ — Maison de Parfum

> An invisible signature.

NOIRÉ is a commercially reusable e-commerce software platform demonstrated through a fictional luxury fragrance house. The project aims to pair a distinctive digital flagship with product discovery, commerce operations, administration, and white-label customization; it is not a generic academic storefront.

## Status

F00 is accepted; B01 identity and B02 product concepts are owner-approved and closed. B03 packaging concepts remain preserved, while further packaging visualization and 3D work are deferred. The Nocturne 3D master is a technically functional, visually rejected proof of concept. [P01 Product Strategy](docs/product/P01_PRODUCT_STRATEGY.md) first-release scope is approved; [D01 UX strategy](docs/design/D01_EXPERIENCE_MAP.md) awaits owner review. See [the phase plan](PLAN.md) for current status. GitHub version control is established at youssef-011/noire on main.

## Demonstration scope

The house, products, and proposed scent notes are fictional. Consistent, curated AI-generated product imagery is planned as fictional demonstration content, subject to later asset review. Disclose the demonstration wherever a visitor could mistake it for a real offer. Do not invent final prices, formulas, stock, origins, safety statements, or commercial claims. Trademark and domain availability have not been verified.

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

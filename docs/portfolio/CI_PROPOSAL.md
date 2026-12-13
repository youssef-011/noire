# Minimal CI proposal — disabled

GitHub currently reports zero workflows. This proposal is documentation only. Before activation, verify and pin checkout/setup-python to reviewed immutable commit SHAs, confirm free public-repository runner eligibility and billing limits, and approve publication clearance. Do not upload artifacts or local photography. Hosted behavior is unverified.

Use a single Windows job because the importer uses the built-in Windows JPEG codec. Create a solid synthetic JPEG solely as the existing tests' fixture; do not publish it or substitute it for product imagery. Run on pull_request and manual workflow_dispatch; never pull_request_target. Limit permissions to contents: read, disable persisted checkout credentials, and set a 10-minute timeout. No secrets or live databases are required.

Proposed workflow (action major tags must be replaced with verified SHAs before enablement):

```yaml
name: Local-demo regression
on: [pull_request, workflow_dispatch]
permissions:
  contents: read
jobs:
  regression:
    runs-on: windows-latest
    timeout-minutes: 10
    steps:
      - uses: actions/checkout@v4
        with:
          persist-credentials: false
      - uses: actions/setup-python@v5
        with:
          python-version: '3.14.7'
      - name: Install locked development packages
        run: python -m pip install --only-binary=:all: --require-hashes -r requirements-dev.lock
      - name: Synthetic JPEG fixture
        shell: pwsh
        run: |
          $fixture = Join-Path $PWD 'docs/design/prototype/images/home/noire-home-hero-16x9.jpg'
          if (Test-Path -LiteralPath $fixture) { throw 'Refusing to overwrite an existing asset' }
          New-Item -ItemType Directory -Force (Split-Path $fixture) | Out-Null
          Add-Type -AssemblyName System.Drawing
          $bitmap = [System.Drawing.Bitmap]::new(2400, 1350)
          try { $bitmap.Save($fixture, [System.Drawing.Imaging.ImageFormat]::Jpeg) }
          finally { $bitmap.Dispose() }
      - name: Verify with disposable data
        shell: python
        run: |
          import os, secrets, tempfile
          from pathlib import Path
          os.environ['NOIRE_SECRET_KEY'] = secrets.token_urlsafe(64)
          os.environ['DJANGO_SETTINGS_MODULE'] = 'config.settings'
          from django.conf import settings
          with tempfile.TemporaryDirectory() as work:
              settings.DATABASES['default']['NAME'] = Path(work) / 'demo.sqlite3'
              import django
              django.setup()
              from django.core.management import call_command
              from django.db import connections
              call_command('check')
              call_command('migrate', verbosity=0)
              call_command('migrate', check=True)
              call_command('makemigrations', check=True, dry_run=True)
              call_command('seed_catalogue')
              call_command('seed_catalogue')
              call_command('test', interactive=False)
              connections.close_all()
      - name: Dependency and existing domain type checks
        shell: pwsh
        run: |
          python -m pip check
          if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }
          ty check commerce/orders/domain.py
```

Fresh source checkouts exclude private fonts and photography. The JPEG fixture is required by existing photography tests; without it those tests cannot be claimed reproducible from source alone. Browser/media QA remains a separate local procedure. No package installation or hosted execution was performed for this proposal.

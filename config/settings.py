"""Local, single-business demonstration settings."""
import os
from pathlib import Path

from django.core.exceptions import ImproperlyConfigured

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = Path("D:/NOIRE/dev/data")
SECRET_KEY = os.environ.get("NOIRE_SECRET_KEY", "")
if len(SECRET_KEY) < 50:
    raise ImproperlyConfigured("Supply a random NOIRE_SECRET_KEY of at least 50 characters.")

DEBUG = False
ALLOWED_HOSTS = ["localhost", "127.0.0.1", "[::1]"]
ROOT_URLCONF = "config.urls"
INSTALLED_APPS = [
    "storefront", "studio", "django.contrib.staticfiles", "django.contrib.auth",
    "django.contrib.contenttypes", "django.contrib.sessions", "django.contrib.messages",
    "commerce.catalogue", "commerce.orders", "commerce.branding",
]
MIDDLEWARE = [
    "django.middleware.security.SecurityMiddleware", "django.contrib.sessions.middleware.SessionMiddleware",
    "django.middleware.common.CommonMiddleware", "commerce.branding.images.bound_uploads",
    "django.middleware.csrf.CsrfViewMiddleware",
    "django.contrib.auth.middleware.AuthenticationMiddleware", "django.contrib.messages.middleware.MessageMiddleware",
    "django.middleware.clickjacking.XFrameOptionsMiddleware",
    "config.middleware.DatabaseBusy",
]
TEMPLATES = [{"BACKEND": "django.template.backends.django.DjangoTemplates",
              "DIRS": [BASE_DIR / "templates"], "APP_DIRS": True,
              "OPTIONS": {"context_processors": ["django.template.context_processors.request",
                                                 "django.contrib.messages.context_processors.messages",
                                                 "commerce.branding.presentation.brand_context"]}}]
DATABASES = {"default": {"ENGINE": "django.db.backends.sqlite3",
                         "NAME": DATA_DIR / "noire.sqlite3",
                         "OPTIONS": {"timeout": 5, "transaction_mode": "IMMEDIATE"}}}
STATIC_URL = "/static/"
CATALOGUE_IMAGES = BASE_DIR / "static/catalogue"
STATICFILES_DIRS = [BASE_DIR / "static", ("fonts", BASE_DIR / "assets/brand/fonts"),
                    ("icons", BASE_DIR / "assets/brand/logos/favicons"),
                    (str(Path("images/home")), BASE_DIR / "docs/design/prototype/images/home")]
DATA_UPLOAD_MAX_NUMBER_FILES = 2
DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"
USE_TZ = True
TIME_ZONE = "UTC"
SESSION_COOKIE_HTTPONLY = True
SESSION_COOKIE_SAMESITE = "Lax"
SECURE_REFERRER_POLICY = "same-origin"
AUTH_PASSWORD_VALIDATORS = [{"NAME": "django.contrib.auth.password_validation." + name}
                            for name in ("MinimumLengthValidator", "CommonPasswordValidator",
                                         "UserAttributeSimilarityValidator", "NumericPasswordValidator")]

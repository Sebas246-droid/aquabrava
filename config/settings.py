"""Configuración de Django para Aqua Brava."""
import os
from pathlib import Path

import dj_database_url
from django.core.exceptions import ImproperlyConfigured
from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent.parent
load_dotenv(BASE_DIR / ".env")  # en local lee .env; en producción usa las variables del servidor


def env_list(name, default=""):
    return [x.strip() for x in os.environ.get(name, default).split(",") if x.strip()]


DEBUG = os.environ.get("DJANGO_DEBUG", "0") == "1"
SECRET_KEY = os.environ.get("DJANGO_SECRET_KEY", "")
if not SECRET_KEY:
    if not DEBUG:
        raise ImproperlyConfigured("Define DJANGO_SECRET_KEY en producción.")
    SECRET_KEY = "dev-only-insecure-key"

ALLOWED_HOSTS = env_list("DJANGO_ALLOWED_HOSTS", "localhost,127.0.0.1")
CSRF_TRUSTED_ORIGINS = env_list("DJANGO_CSRF_TRUSTED_ORIGINS")  # ej. https://aquabrava.mx,https://www.aquabrava.mx

# Railway: agrega su dominio público automáticamente y permite su healthcheck
RAILWAY_PUBLIC_DOMAIN = os.environ.get("RAILWAY_PUBLIC_DOMAIN")
if RAILWAY_PUBLIC_DOMAIN:
    ALLOWED_HOSTS.append(RAILWAY_PUBLIC_DOMAIN)
    CSRF_TRUSTED_ORIGINS.append(f"https://{RAILWAY_PUBLIC_DOMAIN}")
if os.environ.get("RAILWAY_ENVIRONMENT"):
    ALLOWED_HOSTS.append("healthcheck.railway.app")

INSTALLED_APPS = [
    "admin_es",  # español para los textos del tema del panel
    "unfold",  # tema del panel de administración (debe ir antes de admin)
    "unfold.contrib.filters",
    "modeltranslation",  # debe ir antes de admin
    "django.contrib.admin",
    "django.contrib.auth",
    "django.contrib.contenttypes",
    "django.contrib.sessions",
    "django.contrib.messages",
    "django.contrib.staticfiles",
    "django.contrib.humanize",
    "django.contrib.sitemaps",
    "core",
]

MIDDLEWARE = [
    "django.middleware.security.SecurityMiddleware",
    "whitenoise.middleware.WhiteNoiseMiddleware",
    "django.contrib.sessions.middleware.SessionMiddleware",
    "django.middleware.locale.LocaleMiddleware",
    "django.middleware.common.CommonMiddleware",
    "django.middleware.csrf.CsrfViewMiddleware",
    "django.contrib.auth.middleware.AuthenticationMiddleware",
    "django.contrib.messages.middleware.MessageMiddleware",
    "django.middleware.clickjacking.XFrameOptionsMiddleware",
]

ROOT_URLCONF = "config.urls"

TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        "DIRS": [BASE_DIR / "templates"],
        "APP_DIRS": True,
        "OPTIONS": {
            "context_processors": [
                "django.template.context_processors.request",
                "django.contrib.auth.context_processors.auth",
                "django.contrib.messages.context_processors.messages",
                "core.context_processors.site",
            ],
        },
    },
]

WSGI_APPLICATION = "config.wsgi.application"

# PostgreSQL si existe DATABASE_URL; si no, SQLite local
DATABASES = {
    "default": dj_database_url.config(
        default=f"sqlite:///{BASE_DIR / 'db.sqlite3'}",
        conn_max_age=600,
        conn_health_checks=True,
    )
}

AUTH_PASSWORD_VALIDATORS = [
    {"NAME": "django.contrib.auth.password_validation.UserAttributeSimilarityValidator"},
    {"NAME": "django.contrib.auth.password_validation.MinimumLengthValidator"},
    {"NAME": "django.contrib.auth.password_validation.CommonPasswordValidator"},
    {"NAME": "django.contrib.auth.password_validation.NumericPasswordValidator"},
]

from django.utils.translation import gettext_lazy as _

LANGUAGE_CODE = "es"
LANGUAGES = [("es", _("Español")), ("en", _("English"))]
LOCALE_PATHS = [BASE_DIR / "locale"]

# Traducción de contenido (experiencias, guías…) desde el admin
MODELTRANSLATION_DEFAULT_LANGUAGE = "es"
MODELTRANSLATION_FALLBACK_LANGUAGES = ("es",)
TIME_ZONE = "America/Merida"
USE_I18N = True
USE_TZ = True

STATIC_URL = "static/"
STATICFILES_DIRS = [BASE_DIR / "static"]
STATIC_ROOT = BASE_DIR / "staticfiles"
STORAGES = {
    "default": {"BACKEND": "django.core.files.storage.FileSystemStorage"},
    "staticfiles": {
        "BACKEND": "whitenoise.storage.CompressedManifestStaticFilesStorage"
        if not DEBUG else "django.contrib.staticfiles.storage.StaticFilesStorage"
    },
}

MEDIA_URL = "media/"
# En producción apunta esto a un disco persistente (ej. /data/media)
MEDIA_ROOT = Path(os.environ.get("DJANGO_MEDIA_ROOT", BASE_DIR / "media"))
SERVE_MEDIA = DEBUG or os.environ.get("DJANGO_SERVE_MEDIA", "1") == "1"

DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"

# Después de iniciar sesión (aunque se entre directo a /admin/login/) ir al panel
LOGIN_URL = "/admin/login/"
LOGIN_REDIRECT_URL = "/admin/"

# --- Datos de la marca (edítalos o ponlos como variables de entorno) ---
AQUABRAVA = {
    "name": "Aqua Brava",
    "tagline": "En el mar de Yucatán",
    "location": "Progreso, Yucatán",
    # Formato internacional sin '+' ni espacios, ej. 5219991234567
    "whatsapp": os.environ.get("AQUABRAVA_WHATSAPP", "5210000000000"),
    "email": os.environ.get("AQUABRAVA_EMAIL", "hola@aquabrava.mx"),
    "instagram": "https://www.instagram.com/aquabrava.mx/",
}
X_FRAME_OPTIONS = "DENY"

# --- Seguridad en producción ---
if not DEBUG:
    SECURE_PROXY_SSL_HEADER = ("HTTP_X_FORWARDED_PROTO", "https")
    SECURE_SSL_REDIRECT = os.environ.get("DJANGO_SSL_REDIRECT", "1") == "1"
    SECURE_REDIRECT_EXEMPT = [r"^healthz/$"]  # el healthcheck interno llega por http
    SESSION_COOKIE_SECURE = True
    CSRF_COOKIE_SECURE = True
    SECURE_HSTS_SECONDS = int(os.environ.get("DJANGO_HSTS_SECONDS", "3600"))
    SECURE_CONTENT_TYPE_NOSNIFF = True
    SECURE_REFERRER_POLICY = "strict-origin-when-cross-origin"

LOGGING = {
    "version": 1,
    "disable_existing_loggers": False,
    "handlers": {"console": {"class": "logging.StreamHandler"}},
    "root": {"handlers": ["console"], "level": "INFO"},
}


# --- Panel de administración (Unfold) ---
from django.templatetags.static import static  # noqa: E402
from django.urls import reverse_lazy  # noqa: E402

UNFOLD = {
    "SITE_TITLE": "Aqua Brava",
    "SITE_HEADER": "Aqua Brava",
    "SITE_SUBHEADER": "Panel de administración",
    "SITE_URL": "/",
    "SITE_ICON": lambda request: static("img/logo.svg"),
    "SITE_FAVICONS": [{"rel": "icon", "type": "image/svg+xml", "href": lambda request: static("img/logo.svg")}],
    "SHOW_HISTORY": True,
    "SHOW_VIEW_ON_SITE": True,
    "DASHBOARD_CALLBACK": "core.dashboard.dashboard_callback",
    "STYLES": [lambda request: static("css/admin.css")],
    "COLORS": {
        # Neutros cálidos (arena) y primario verde mar, tomados del logo
        "base": {
            "50": "#FAF8F4", "100": "#F3EFE7", "200": "#E6E0D4", "300": "#D2CABB", "400": "#A39D90",
            "500": "#78746A", "600": "#5B5A52", "700": "#45463F", "800": "#2C302B", "900": "#1A201D", "950": "#0E1412",
        },
        "primary": {
            "50": "#EEF6F4", "100": "#D5EBE6", "200": "#ABD6CD", "300": "#7FB8B0", "400": "#4E9A91", "500": "#2E7D78",
            "600": "#236660", "700": "#1B514C", "800": "#15403B", "900": "#12302A", "950": "#0B1F1A",
        },
    },
    "SIDEBAR": {
        "show_search": True,
        "show_all_applications": False,
        "navigation": [
            {
                "title": "General",
                "items": [
                    {"title": "Inicio", "icon": "space_dashboard", "link": reverse_lazy("admin:index")},
                    {"title": "Ver sitio web", "icon": "open_in_new", "link": "/", "active": lambda request: False},
                ],
            },
            {
                "title": "Ventas",
                "items": [
                    {
                        "title": "Solicitudes de reserva",
                        "icon": "inbox",
                        "link": reverse_lazy("admin:core_inquiry_changelist"),
                        "badge": "core.dashboard.new_inquiries_badge",
                    },
                ],
            },
            {
                "title": "Catálogo",
                "items": [
                    {"title": "Paquetes", "icon": "luggage", "link": reverse_lazy("admin:core_package_changelist")},
                    {"title": "Experiencias", "icon": "sailing", "link": reverse_lazy("admin:core_experience_changelist")},
                    {"title": "Categorías", "icon": "category", "link": reverse_lazy("admin:core_category_changelist")},
                ],
            },
            {
                "title": "Contenido",
                "items": [
                    {"title": "Guías de viaje", "icon": "menu_book", "link": reverse_lazy("admin:core_guide_changelist")},
                    {"title": "Testimonios", "icon": "reviews", "link": reverse_lazy("admin:core_testimonial_changelist")},
                ],
            },
            {
                "title": "Ajustes",
                "items": [
                    {"title": "Configuración del sitio", "icon": "tune", "link": reverse_lazy("admin:core_siteconfig_changelist")},
                ],
            },
            {
                "title": "Equipo",
                "collapsible": True,
                "items": [
                    {"title": "Usuarios", "icon": "person", "link": reverse_lazy("admin:auth_user_changelist")},
                    {"title": "Grupos y permisos", "icon": "group", "link": reverse_lazy("admin:auth_group_changelist")},
                ],
            },
        ],
    },
}

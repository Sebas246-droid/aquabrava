from django.conf import settings
from django.urls import translate_url

from .models import Category, SiteConfig


def site_info():
    """Datos de contacto: lo que se capture en el panel; si está vacío, lo de settings."""
    cfg = SiteConfig.load()
    base = settings.AQUABRAVA
    return {
        **base,
        "whatsapp": cfg.whatsapp or base["whatsapp"],
        "email": cfg.email or base["email"],
        "instagram": cfg.instagram or base["instagram"],
        "location": cfg.location or base["location"],
    }


def site(request):
    # URL de la página actual en cada idioma (selector de idioma + hreflang para Google)
    path = request.get_full_path()
    alternates = [
        {"code": code, "name": name, "url": translate_url(path, code)}
        for code, name in settings.LANGUAGES
    ]
    return {
        "SITE": site_info(),
        "nav_categories": Category.objects.all(),
        "alternates": alternates,
    }

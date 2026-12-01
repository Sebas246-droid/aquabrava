from django.conf import settings
from django.urls import translate_url

from .models import Category


def site(request):
    # URL de la página actual en cada idioma (selector de idioma + hreflang para Google)
    path = request.get_full_path()
    alternates = [
        {"code": code, "name": name, "url": translate_url(path, code)}
        for code, name in settings.LANGUAGES
    ]
    return {
        "SITE": settings.AQUABRAVA,
        "nav_categories": Category.objects.all(),
        "alternates": alternates,
    }

from django.urls import path
from django.utils.translation import gettext_lazy as _

from . import views

app_name = "core"

# Las rutas se traducen: /experiencias/ en español, /en/experiences/ en inglés
urlpatterns = [
    path("", views.home, name="home"),
    path(_("experiencias/"), views.experience_list, name="experience_list"),
    path(_("experiencias/<slug:slug>/"), views.experience_detail, name="experience_detail"),
    path(_("paquetes/"), views.package_list, name="package_list"),
    path(_("paquetes/<slug:slug>/"), views.package_detail, name="package_detail"),
    path(_("guias/"), views.guide_list, name="guide_list"),
    path(_("guias/<slug:slug>/"), views.guide_detail, name="guide_detail"),
    path(_("nosotros/"), views.about, name="about"),
    path(_("contacto/"), views.contact, name="contact"),
]

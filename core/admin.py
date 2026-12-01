import re

from django.contrib import admin, messages
from django.contrib.auth.admin import GroupAdmin as BaseGroupAdmin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from django.contrib.auth.models import Group, User
from django.shortcuts import redirect
from django.utils.html import format_html
from modeltranslation.admin import TranslationAdmin, TranslationStackedInline, TranslationTabularInline
from unfold.admin import ModelAdmin, StackedInline, TabularInline
from unfold.contrib.filters.admin import ChoicesDropdownFilter, RangeDateFilter, RelatedDropdownFilter
from unfold.decorators import action, display
from unfold.forms import AdminPasswordChangeForm, UserChangeForm, UserCreationForm

from .models import (Category, Experience, GalleryImage, Guide, GuideFAQ, Inquiry, Package, PackageDay,
                     SiteConfig, Testimonial)


def tabs(general, fields, general_title="General", general_help=""):
    """Formulario en pestañas: General (precio, foto, publicación) / Español / English."""
    return (
        (general_title, {"classes": ["tab"], "fields": general, "description": general_help}),
        ("Textos en español", {"classes": ["tab"], "fields": [f"{f}_es" for f in fields]}),
        ("Textos en inglés", {"classes": ["tab"], "fields": [f"{f}_en" for f in fields],
                              "description": "Lo que escribas aquí se muestra en la versión en inglés del sitio (/en/). "
                                             "Si dejas un campo vacío, se mostrará el texto en español."}),
    )


def thumb(image):
    if image:
        return format_html('<img src="{}" class="ab-thumb" alt="">', image.url)
    return format_html('<span class="ab-thumb--empty material-symbols-outlined">image</span>')


def price_label(price):
    return f"${price:,.0f} MXN" if price else "A cotizar"


def clean_labels(form):
    """Quita el «[es]» / «[en]» de las etiquetas: ya lo indica la pestaña."""
    for field in form.base_fields.values():
        if field.label:
            field.label = str(field.label).replace(" [es]", "").replace(" [en]", "")
    return form


class BrandAdmin(ModelAdmin, TranslationAdmin):
    """Base para modelos con contenido en dos idiomas."""
    warn_unsaved_form = True
    list_filter_submit = True

    def get_form(self, request, obj=None, **kwargs):
        return clean_labels(super().get_form(request, obj, **kwargs))


# ---------- Usuarios (con el mismo estilo) ----------
admin.site.unregister(User)
admin.site.unregister(Group)


@admin.register(User)
class UserAdmin(BaseUserAdmin, ModelAdmin):
    form = UserChangeForm
    add_form = UserCreationForm
    change_password_form = AdminPasswordChangeForm


@admin.register(Group)
class GroupAdmin(BaseGroupAdmin, ModelAdmin):
    pass


# ---------- Catálogo ----------
@admin.register(Category)
class CategoryAdmin(BrandAdmin):
    list_display = ("name", "tagline", "experiences_count", "order")
    list_editable = ("order",)
    prepopulated_fields = {"slug": ("name_es",)}
    fieldsets = tabs(["slug", "icon", "order"], ["name", "tagline"])

    @display(description="Experiencias")
    def experiences_count(self, obj):
        return obj.experiences.count()


class CleanLabelsInline:
    def get_formset(self, request, obj=None, **kwargs):
        formset = super().get_formset(request, obj, **kwargs)
        for name, field in formset.form.base_fields.items():
            if field.label and name.endswith("_es"):
                field.label = str(field.label).replace("[es]", "(español)")
            elif field.label and name.endswith("_en"):
                field.label = str(field.label).replace("[en]", "(inglés)")
        return formset


class GalleryInline(CleanLabelsInline, TabularInline, TranslationTabularInline):
    model = GalleryImage
    extra = 0
    tab = True
    fields = ("image", "caption_es", "caption_en", "order")
    verbose_name_plural = "Galería de fotos"


@admin.register(Experience)
class ExperienceAdmin(BrandAdmin):
    list_display = ("cover", "title_display", "category", "price", "is_featured", "is_active", "order")
    list_display_links = ("cover", "title_display")
    list_editable = ("is_featured", "is_active", "order")
    list_filter = (("category", RelatedDropdownFilter), "is_featured", "is_active")
    search_fields = ("title_es", "title_en", "summary_es")
    prepopulated_fields = {"slug": ("title_es",)}
    inlines = [GalleryInline]
    fieldsets = tabs(
        ["category", "price_from", "image", ("is_active", "is_featured"), "order", "slug"],
        ["title", "subtitle", "summary", "description", "highlights", "price_unit", "duration", "capacity", "location"],
        general_help="Precio, foto y publicación. Los textos (título, descripción, duración…) van en las pestañas de idioma.",
    )

    @display(description="")
    def cover(self, obj):
        return thumb(obj.image)

    @display(description="Experiencia", header=True)
    def title_display(self, obj):
        return obj.title, obj.duration or ""

    @display(description="Precio")
    def price(self, obj):
        return price_label(obj.price_from)


class PackageDayInline(CleanLabelsInline, StackedInline, TranslationStackedInline):
    model = PackageDay
    extra = 0
    tab = True
    fields = ("day", ("title_es", "title_en"), ("description_es", "description_en"))
    verbose_name_plural = "Itinerario día por día"


@admin.register(Package)
class PackageAdmin(BrandAdmin):
    list_display = ("cover_thumb", "title_display", "price", "days_count", "is_featured", "is_active", "order")
    list_display_links = ("cover_thumb", "title_display")
    list_editable = ("is_featured", "is_active", "order")
    list_filter = ("is_featured", "is_active")
    search_fields = ("title_es", "title_en", "summary_es")
    prepopulated_fields = {"slug": ("title_es",)}
    filter_horizontal = ("experiences",)
    inlines = [PackageDayInline]
    fieldsets = tabs(
        ["price_from", "cover", ("is_active", "is_featured"), "experiences", "order", "slug"],
        ["title", "subtitle", "summary", "description", "includes", "duration", "capacity"],
        general_help="Precio, foto y publicación. Los textos van en las pestañas de idioma y el itinerario en «Itinerario día por día».",
    )

    @display(description="")
    def cover_thumb(self, obj):
        return thumb(obj.cover)

    @display(description="Paquete", header=True)
    def title_display(self, obj):
        return obj.title, obj.duration or ""

    @display(description="Precio")
    def price(self, obj):
        return price_label(obj.price_from)

    @display(description="Días")
    def days_count(self, obj):
        return obj.days.count()


# ---------- Contenido ----------
class GuideFAQInline(CleanLabelsInline, StackedInline, TranslationStackedInline):
    model = GuideFAQ
    extra = 0
    tab = True
    fields = (("question_es", "question_en"), ("answer_es", "answer_en"), "order")
    verbose_name_plural = "Preguntas frecuentes"


@admin.register(Guide)
class GuideAdmin(BrandAdmin):
    list_display = ("cover_thumb", "title_display", "is_published", "is_featured", "published_at")
    list_display_links = ("cover_thumb", "title_display")
    list_editable = ("is_published", "is_featured")
    list_filter = ("is_published", "is_featured")
    search_fields = ("title_es", "title_en", "body_es")
    prepopulated_fields = {"slug": ("title_es",)}
    filter_horizontal = ("related_experiences",)
    inlines = [GuideFAQInline]
    fieldsets = tabs(
        ["cover", ("is_published", "is_featured"), "related_experiences", "reading_minutes", "published_at", "slug"],
        ["title", "excerpt", "body", "seo_title", "seo_description"],
    )

    @display(description="")
    def cover_thumb(self, obj):
        return thumb(obj.cover)

    @display(description="Guía", header=True)
    def title_display(self, obj):
        return obj.title, f"{obj.reading_minutes} min de lectura"


@admin.register(Testimonial)
class TestimonialAdmin(BrandAdmin):
    list_display = ("author", "origin", "experience", "rating", "is_active")
    list_editable = ("is_active",)
    fieldsets = tabs(["author", "experience", "rating", "is_active"], ["quote", "origin"])


# ---------- Ventas ----------
def whatsapp_number(phone):
    digits = re.sub(r"\D", "", phone or "")
    if len(digits) == 10:  # número mexicano sin lada de país
        digits = "52" + digits
    return digits


@admin.register(Inquiry)
class InquiryAdmin(ModelAdmin):
    list_display = ("client", "interest_display", "date", "guests", "language_display", "status_display", "reply", "created")
    list_display_links = ("client",)
    list_filter = (("status", ChoicesDropdownFilter), "language", ("created", RangeDateFilter))
    list_filter_submit = True
    search_fields = ("name", "email", "phone")
    readonly_fields = ("created", "language", "reply")
    actions = ["mark_contacted", "mark_confirmed", "mark_closed"]
    fieldsets = (
        ("Cliente", {"fields": [("name", "language"), ("email", "phone"), "reply"]}),
        ("Solicitud", {"fields": [("package", "experience"), ("date", "guests"), "message"]}),
        ("Seguimiento", {"fields": [("status", "created")]}),
    )

    @display(description="Cliente", header=True)
    def client(self, obj):
        return obj.name, obj.email

    @display(description="Interés")
    def interest_display(self, obj):
        if obj.package:
            return f"Paquete · {obj.package}"
        return obj.experience or "Consulta general"

    @display(description="Idioma", label={"ES": "info", "EN": "warning"})
    def language_display(self, obj):
        return obj.language.upper()

    @display(description="Estatus", label={
        "Nueva": "warning", "Contactado": "info", "Confirmada": "success", "Cerrada": "danger"})
    def status_display(self, obj):
        return obj.get_status_display()

    @display(description="Responder")
    def reply(self, obj):
        number = whatsapp_number(obj.phone)
        if not number:
            return "—"
        greeting = "Hi" if obj.language == "en" else "Hola"
        return format_html(
            '<a class="ab-wa" href="https://wa.me/{}?text={}%20{}%2C%20" target="_blank" rel="noopener">'
            '<span class="material-symbols-outlined" style="font-size:16px">chat</span> WhatsApp</a>',
            number, greeting, obj.name.split()[0] if obj.name else "",
        )

    def _set_status(self, request, queryset, status, label):
        updated = queryset.update(status=status)
        self.message_user(request, f"{updated} solicitud(es) marcadas como «{label}».", messages.SUCCESS)

    @action(description="Marcar como contactado")
    def mark_contacted(self, request, queryset):
        self._set_status(request, queryset, Inquiry.Status.CONTACTED, "Contactado")

    @action(description="Marcar como confirmada")
    def mark_confirmed(self, request, queryset):
        self._set_status(request, queryset, Inquiry.Status.CONFIRMED, "Confirmada")

    @action(description="Marcar como cerrada")
    def mark_closed(self, request, queryset):
        self._set_status(request, queryset, Inquiry.Status.CLOSED, "Cerrada")


# ---------- Configuración ----------
@admin.register(SiteConfig)
class SiteConfigAdmin(ModelAdmin):
    """Un solo registro: el menú abre directo el formulario."""
    fieldsets = (
        ("Contacto", {
            "fields": ["whatsapp", "email", "instagram", "location"],
            "description": "Estos datos se usan en todo el sitio: botón de WhatsApp, pie de página y página de contacto.",
        }),
    )

    def changelist_view(self, request, extra_context=None):
        return redirect("admin:core_siteconfig_change", SiteConfig.load().pk)

    def has_add_permission(self, request):
        return False

    def has_delete_permission(self, request, obj=None):
        return False

    def response_change(self, request, obj):
        self.message_user(request, "Configuración guardada.", messages.SUCCESS)
        return redirect("admin:core_siteconfig_change", obj.pk)

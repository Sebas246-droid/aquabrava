from django.contrib import admin
from modeltranslation.admin import TabbedTranslationAdmin, TranslationTabularInline, TranslationStackedInline

from .models import Category, Experience, GalleryImage, Guide, GuideFAQ, Inquiry, Testimonial


@admin.register(Category)
class CategoryAdmin(TabbedTranslationAdmin):
    list_display = ("name", "order")
    list_editable = ("order",)
    prepopulated_fields = {"slug": ("name_es",)}


class GalleryInline(TranslationTabularInline):
    model = GalleryImage
    extra = 1


@admin.register(Experience)
class ExperienceAdmin(TabbedTranslationAdmin):
    list_display = ("title", "category", "price_from", "is_featured", "is_active", "order")
    list_editable = ("is_featured", "is_active", "order")
    list_filter = ("category", "is_featured", "is_active")
    search_fields = ("title_es", "title_en", "summary_es")
    prepopulated_fields = {"slug": ("title_es",)}
    inlines = [GalleryInline]


class GuideFAQInline(TranslationStackedInline):
    model = GuideFAQ
    extra = 1


@admin.register(Guide)
class GuideAdmin(TabbedTranslationAdmin):
    list_display = ("title", "is_published", "is_featured", "published_at")
    list_editable = ("is_published", "is_featured")
    list_filter = ("is_published", "is_featured")
    search_fields = ("title_es", "title_en", "body_es")
    prepopulated_fields = {"slug": ("title_es",)}
    filter_horizontal = ("related_experiences",)
    inlines = [GuideFAQInline]
    fieldsets = (
        (None, {"fields": ("title", "slug", "excerpt", "cover", "body", "reading_minutes")}),
        ("Venta", {"fields": ("related_experiences",), "description": "Experiencias que se ofrecen al final de la guía."}),
        ("Google (SEO)", {"fields": ("seo_title", "seo_description")}),
        ("Publicación", {"fields": ("is_published", "is_featured", "published_at")}),
    )


@admin.register(Testimonial)
class TestimonialAdmin(TabbedTranslationAdmin):
    list_display = ("author", "origin", "experience", "is_active")
    list_editable = ("is_active",)


@admin.register(Inquiry)
class InquiryAdmin(admin.ModelAdmin):
    list_display = ("name", "experience", "date", "guests", "phone", "language", "status", "created")
    list_filter = ("status", "language", "experience")
    list_editable = ("status",)
    search_fields = ("name", "email", "phone")
    readonly_fields = ("created", "language")

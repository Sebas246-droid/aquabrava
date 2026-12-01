"""Campos que se pueden escribir en español e inglés desde el admin."""
from modeltranslation.translator import TranslationOptions, register

from .models import Category, Experience, GalleryImage, Guide, GuideFAQ, Package, PackageDay, Testimonial


@register(Category)
class CategoryTR(TranslationOptions):
    fields = ("name", "tagline")


@register(Experience)
class ExperienceTR(TranslationOptions):
    fields = ("title", "subtitle", "summary", "description", "highlights", "price_unit", "duration", "capacity", "location")


@register(GalleryImage)
class GalleryImageTR(TranslationOptions):
    fields = ("caption",)


@register(Testimonial)
class TestimonialTR(TranslationOptions):
    fields = ("quote", "origin")


@register(Guide)
class GuideTR(TranslationOptions):
    fields = ("title", "excerpt", "body", "seo_title", "seo_description")


@register(GuideFAQ)
class GuideFAQTR(TranslationOptions):
    fields = ("question", "answer")


@register(Package)
class PackageTR(TranslationOptions):
    fields = ("title", "subtitle", "summary", "description", "includes", "duration", "capacity")


@register(PackageDay)
class PackageDayTR(TranslationOptions):
    fields = ("title", "description")

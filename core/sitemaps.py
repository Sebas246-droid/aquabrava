from django.contrib.sitemaps import Sitemap
from django.urls import reverse

from .models import Experience, Guide, Package


class StaticSitemap(Sitemap):
    i18n = True
    alternates = True
    x_default = True
    priority = 0.8

    def items(self):
        return ["core:home", "core:experience_list", "core:package_list", "core:guide_list", "core:about", "core:contact"]

    def location(self, item):
        return reverse(item)


class ExperienceSitemap(Sitemap):
    i18n = True
    alternates = True
    x_default = True
    priority = 0.9

    def items(self):
        return Experience.objects.filter(is_active=True)


class GuideSitemap(Sitemap):
    i18n = True
    alternates = True
    x_default = True
    priority = 0.7

    def items(self):
        return Guide.objects.filter(is_published=True)

    def lastmod(self, obj):
        return obj.updated


class PackageSitemap(Sitemap):
    i18n = True
    alternates = True
    x_default = True
    priority = 0.9

    def items(self):
        return Package.objects.filter(is_active=True)


sitemaps = {"static": StaticSitemap, "packages": PackageSitemap, "experiences": ExperienceSitemap, "guides": GuideSitemap}

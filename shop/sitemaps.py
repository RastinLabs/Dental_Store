from django.contrib.sitemaps import Sitemap

from .models import Category, Product


class ProductSitemap(Sitemap):
    priority = 0.8

    def items(self):
        return Product.objects.filter(is_active=True)

    def lastmod(self, obj):
        return obj.updated


class CategorySitemap(Sitemap):
    priority = 0.7

    def items(self):
        return Category.objects.filter(is_active=True)

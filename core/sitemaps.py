from django.contrib.sitemaps import Sitemap
from django.urls import reverse


class StaticSitemap(Sitemap):
    priority = 0.6

    def items(self):
        return ["core:home", "core:about", "core:contact", "core:faq", "shop:product_list", "blog:post_list"]

    def location(self, item):
        return reverse(item)

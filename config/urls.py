from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.contrib.sitemaps.views import sitemap
from django.urls import include, path

from blog.sitemaps import PostSitemap
from core.sitemaps import StaticSitemap
from shop.sitemaps import CategorySitemap, ProductSitemap

sitemaps = {
    "static": StaticSitemap,
    "products": ProductSitemap,
    "categories": CategorySitemap,
    "posts": PostSitemap,
}

urlpatterns = [
    path("admin/", admin.site.urls),
    path("sitemap.xml", sitemap, {"sitemaps": sitemaps}, name="sitemap"),
    path("blog/", include("blog.urls")),
    path("shop/", include("shop.urls")),
    path("", include("core.urls")),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

handler404 = "core.views.custom_404"

admin.site.site_header = "مدیریت دنتالاین"
admin.site.site_title = "دنتالاین"
admin.site.index_title = "پنل مدیریت فروشگاه"

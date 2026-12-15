from django.conf import settings

from shop.cart import Cart
from shop.models import Category


def site(request):
    return {
        "SITE_NAME": settings.SITE_NAME,
        "SITE_TAGLINE": settings.SITE_TAGLINE,
        "SITE_PHONE": settings.SITE_PHONE,
        "SITE_EMAIL": settings.SITE_EMAIL,
        "SITE_ADDRESS": settings.SITE_ADDRESS,
        "nav_categories": Category.objects.filter(parent__isnull=True, is_active=True),
        "cart_count": len(Cart(request)),
    }

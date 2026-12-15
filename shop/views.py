from django.contrib import messages
from django.core.paginator import Paginator
from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST

from .cart import Cart
from .forms import CheckoutForm
from .models import Brand, Category, Order, OrderItem, Product

SORTS = {
    "new": ("جدیدترین", "-created"),
    "cheap": ("ارزان‌ترین", "price"),
    "expensive": ("گران‌ترین", "-price"),
    "name": ("نام محصول", "name"),
}


def product_list(request, category_slug=None):
    qs = Product.objects.filter(is_active=True).select_related("category", "brand")
    category = None
    if category_slug:
        category = get_object_or_404(Category, slug=category_slug, is_active=True)
        qs = qs.filter(category_id__in=category.descendant_ids())

    q = request.GET.get("q", "").strip()
    if q:
        qs = qs.filter(
            Q(name__icontains=q) | Q(short_description__icontains=q)
            | Q(sku__icontains=q) | Q(brand__name__icontains=q)
        )

    brand_slug = request.GET.get("brand", "")
    if brand_slug:
        qs = qs.filter(brand__slug=brand_slug)

    if request.GET.get("in_stock"):
        qs = qs.filter(stock__gt=0)
    if request.GET.get("discount"):
        qs = qs.filter(old_price__isnull=False)

    for param, lookup in (("min_price", "price__gte"), ("max_price", "price__lte")):
        value = request.GET.get(param, "").strip()
        if value.isdigit():
            qs = qs.filter(**{lookup: int(value)})

    sort = request.GET.get("sort", "new")
    if sort not in SORTS:
        sort = "new"
    qs = qs.order_by(SORTS[sort][1])

    page = Paginator(qs, 12).get_page(request.GET.get("page"))

    return render(request, "shop/product_list.html", {
        "page": page,
        "category": category,
        "subcategories": category.children.filter(is_active=True) if category else None,
        "brands": Brand.objects.all(),
        "sorts": SORTS,
        "current_sort": sort,
        "q": q,
        "current_brand": brand_slug,
    })


def product_detail(request, slug):
    product = get_object_or_404(
        Product.objects.select_related("category", "brand").prefetch_related("specs", "images"),
        slug=slug, is_active=True,
    )
    related = Product.objects.filter(is_active=True, category=product.category).exclude(pk=product.pk)[:4]
    return render(request, "shop/product_detail.html", {"product": product, "related": related})


def cart_detail(request):
    return render(request, "shop/cart.html", {"cart": Cart(request)})


@require_POST
def cart_add(request, product_id):
    product = get_object_or_404(Product, id=product_id, is_active=True)
    try:
        quantity = max(1, int(request.POST.get("quantity", 1)))
    except ValueError:
        quantity = 1
    if not product.in_stock:
        messages.error(request, "این محصول در حال حاضر موجود نیست.")
    else:
        Cart(request).add(product, quantity)
        messages.success(request, f"«{product.name}» به سبد خرید اضافه شد.")
    if request.POST.get("next") == "cart":
        return redirect("shop:cart")
    return redirect(request.META.get("HTTP_REFERER") or product.get_absolute_url())


@require_POST
def cart_update(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    try:
        quantity = int(request.POST.get("quantity", 1))
    except ValueError:
        quantity = 1
    Cart(request).add(product, quantity, override=True)
    return redirect("shop:cart")


@require_POST
def cart_remove(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    Cart(request).remove(product)
    return redirect("shop:cart")


def checkout(request):
    cart = Cart(request)
    if len(cart) == 0:
        messages.info(request, "سبد خرید شما خالی است.")
        return redirect("shop:product_list")

    if request.method == "POST":
        form = CheckoutForm(request.POST)
        if form.is_valid():
            order = form.save()
            for item in cart:
                OrderItem.objects.create(
                    order=order, product=item["product"],
                    price=item["product"].price, quantity=item["quantity"],
                )
            cart.clear()
            request.session["last_order"] = order.code
            return redirect("shop:order_done", code=order.code)
    else:
        form = CheckoutForm()
    return render(request, "shop/checkout.html", {"cart": cart, "form": form})


def order_done(request, code):
    # فقط صاحب سفارش (همان session) می‌تواند صفحه را ببیند
    if request.session.get("last_order") != code:
        return redirect("core:home")
    order = get_object_or_404(Order, code=code)
    return render(request, "shop/order_done.html", {"order": order})

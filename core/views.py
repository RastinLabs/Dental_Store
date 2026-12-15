from django.contrib import messages
from django.shortcuts import redirect, render

from blog.models import Post
from shop.models import Brand, Category, Product

from .forms import ContactForm
from .models import FAQ


def home(request):
    products = Product.objects.filter(is_active=True).select_related("category", "brand")
    context = {
        "featured": products.filter(is_featured=True)[:8],
        "newest": products.order_by("-created")[:4],
        "categories": Category.objects.filter(parent__isnull=True, is_active=True)[:8],
        "brands": Brand.objects.all()[:8],
        "posts": Post.objects.filter(is_published=True)[:3],
        "product_total": products.count(),
        "faqs": FAQ.objects.filter(is_active=True)[:4],
    }
    return render(request, "core/home.html", context)


def about(request):
    return render(request, "core/about.html")


def contact(request):
    if request.method == "POST":
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "پیام شما ثبت شد. کارشناسان ما به‌زودی با شما تماس می‌گیرند.")
            return redirect("core:contact")
    else:
        form = ContactForm()
    return render(request, "core/contact.html", {"form": form})


def faq(request):
    return render(request, "core/faq.html", {"faqs": FAQ.objects.filter(is_active=True)})


def custom_404(request, exception):
    return render(request, "404.html", status=404)

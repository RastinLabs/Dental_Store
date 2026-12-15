from django.core.paginator import Paginator
from django.shortcuts import get_object_or_404, render

from .models import Post, PostCategory


def post_list(request):
    qs = Post.objects.filter(is_published=True).select_related("category")
    cat = request.GET.get("cat")
    if cat:
        qs = qs.filter(category__slug=cat)
    page = Paginator(qs, 9).get_page(request.GET.get("page"))
    return render(request, "blog/post_list.html", {
        "page": page, "categories": PostCategory.objects.all(), "current_cat": cat,
    })


def post_detail(request, slug):
    post = get_object_or_404(Post, slug=slug, is_published=True)
    more = Post.objects.filter(is_published=True).exclude(pk=post.pk)[:3]
    return render(request, "blog/post_detail.html", {"post": post, "more": more})

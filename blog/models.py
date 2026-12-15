from django.db import models
from django.urls import reverse
from django.utils.text import slugify


class PostCategory(models.Model):
    name = models.CharField("نام", max_length=100)
    slug = models.SlugField(max_length=120, unique=True, allow_unicode=True, blank=True)

    class Meta:
        verbose_name = "دسته مقاله"
        verbose_name_plural = "دسته‌های مقاله"

    def __str__(self):
        return self.name

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name, allow_unicode=True)
        super().save(*args, **kwargs)


class Post(models.Model):
    title = models.CharField("عنوان", max_length=220)
    slug = models.SlugField(max_length=240, unique=True, allow_unicode=True, blank=True)
    category = models.ForeignKey(PostCategory, verbose_name="دسته", on_delete=models.SET_NULL, null=True, blank=True, related_name="posts")
    excerpt = models.CharField("خلاصه", max_length=300)
    content = models.TextField("متن مقاله (پشتیبانی از HTML)")
    cover = models.ImageField("تصویر شاخص", upload_to="blog/", blank=True)
    reading_minutes = models.PositiveSmallIntegerField("زمان مطالعه (دقیقه)", default=5)
    is_published = models.BooleanField("منتشر شده", default=True)
    created = models.DateTimeField("تاریخ انتشار", auto_now_add=True)

    class Meta:
        ordering = ["-created"]
        verbose_name = "مقاله"
        verbose_name_plural = "مقاله‌ها"

    def __str__(self):
        return self.title

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title, allow_unicode=True)
        super().save(*args, **kwargs)

    def get_absolute_url(self):
        return reverse("blog:post_detail", args=[self.slug])

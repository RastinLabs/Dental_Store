import uuid

from django.db import models
from django.urls import reverse
from django.utils.text import slugify


def make_slug(value):
    return slugify(value, allow_unicode=True)


class Category(models.Model):
    name = models.CharField("نام دسته", max_length=120)
    slug = models.SlugField("اسلاگ", max_length=140, unique=True, allow_unicode=True, blank=True)
    parent = models.ForeignKey(
        "self", verbose_name="دسته والد", null=True, blank=True,
        on_delete=models.CASCADE, related_name="children",
    )
    description = models.TextField("توضیحات", blank=True)
    image = models.ImageField("تصویر", upload_to="categories/", blank=True)
    order = models.PositiveIntegerField("ترتیب", default=0)
    is_active = models.BooleanField("فعال", default=True)

    class Meta:
        ordering = ["order", "name"]
        verbose_name = "دسته‌بندی"
        verbose_name_plural = "دسته‌بندی‌ها"

    def __str__(self):
        return f"{self.parent.name} / {self.name}" if self.parent else self.name

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = make_slug(self.name)
        super().save(*args, **kwargs)

    def get_absolute_url(self):
        return reverse("shop:category", args=[self.slug])

    def descendant_ids(self):
        ids = [self.id]
        for child in self.children.all():
            ids.extend(child.descendant_ids())
        return ids

    @property
    def product_count(self):
        return Product.objects.filter(is_active=True, category_id__in=self.descendant_ids()).count()


class Brand(models.Model):
    name = models.CharField("نام برند", max_length=100)
    slug = models.SlugField("اسلاگ", max_length=120, unique=True, allow_unicode=True, blank=True)
    country = models.CharField("کشور سازنده", max_length=80, blank=True)
    logo = models.ImageField("لوگو", upload_to="brands/", blank=True)

    class Meta:
        ordering = ["name"]
        verbose_name = "برند"
        verbose_name_plural = "برندها"

    def __str__(self):
        return self.name

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = make_slug(self.name)
        super().save(*args, **kwargs)


class Product(models.Model):
    category = models.ForeignKey(Category, verbose_name="دسته‌بندی", on_delete=models.PROTECT, related_name="products")
    brand = models.ForeignKey(Brand, verbose_name="برند", null=True, blank=True, on_delete=models.SET_NULL, related_name="products")
    name = models.CharField("نام محصول", max_length=200)
    slug = models.SlugField("اسلاگ", max_length=220, unique=True, allow_unicode=True, blank=True)
    sku = models.CharField("کد محصول", max_length=40, unique=True)
    short_description = models.CharField("توضیح کوتاه", max_length=250, blank=True)
    description = models.TextField("توضیحات کامل", blank=True)
    price = models.PositiveBigIntegerField("قیمت (تومان)")
    old_price = models.PositiveBigIntegerField("قیمت قبل از تخفیف", null=True, blank=True)
    stock = models.PositiveIntegerField("موجودی", default=0)
    image = models.ImageField("تصویر اصلی", upload_to="products/", blank=True)
    warranty = models.CharField("گارانتی", max_length=120, blank=True)
    is_featured = models.BooleanField("محصول ویژه", default=False)
    is_active = models.BooleanField("فعال", default=True)
    created = models.DateTimeField("تاریخ ایجاد", auto_now_add=True)
    updated = models.DateTimeField("آخرین ویرایش", auto_now=True)

    class Meta:
        ordering = ["-created"]
        verbose_name = "محصول"
        verbose_name_plural = "محصولات"

    def __str__(self):
        return self.name

    def save(self, *args, **kwargs):
        if not self.slug:
            base = make_slug(self.name) or self.sku.lower()
            slug, i = base, 2
            while Product.objects.filter(slug=slug).exclude(pk=self.pk).exists():
                slug = f"{base}-{i}"
                i += 1
            self.slug = slug
        super().save(*args, **kwargs)

    def get_absolute_url(self):
        return reverse("shop:product_detail", args=[self.slug])

    @property
    def in_stock(self):
        return self.stock > 0

    @property
    def discount_percent(self):
        if self.old_price and self.old_price > self.price:
            return round((self.old_price - self.price) * 100 / self.old_price)
        return 0


class ProductImage(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name="images")
    image = models.ImageField("تصویر", upload_to="products/gallery/")
    alt = models.CharField("متن جایگزین", max_length=150, blank=True)

    class Meta:
        verbose_name = "تصویر گالری"
        verbose_name_plural = "گالری تصاویر"


class ProductSpec(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name="specs")
    key = models.CharField("مشخصه", max_length=100)
    value = models.CharField("مقدار", max_length=250)
    order = models.PositiveIntegerField("ترتیب", default=0)

    class Meta:
        ordering = ["order", "id"]
        verbose_name = "مشخصات فنی"
        verbose_name_plural = "مشخصات فنی"

    def __str__(self):
        return f"{self.key}: {self.value}"


def new_order_code():
    return uuid.uuid4().hex[:10].upper()


class Order(models.Model):
    STATUS = [
        ("pending", "در انتظار پرداخت"),
        ("paid", "پرداخت‌شده"),
        ("processing", "در حال آماده‌سازی"),
        ("shipped", "ارسال‌شده"),
        ("done", "تحویل‌شده"),
        ("canceled", "لغو‌شده"),
    ]
    code = models.CharField("کد پیگیری", max_length=12, unique=True, default=new_order_code, editable=False)
    full_name = models.CharField("نام و نام خانوادگی", max_length=120)
    clinic_name = models.CharField("نام مطب / کلینیک", max_length=150, blank=True)
    phone = models.CharField("شماره تماس", max_length=20)
    city = models.CharField("شهر", max_length=80)
    address = models.TextField("آدرس")
    postal_code = models.CharField("کد پستی", max_length=10, blank=True)
    note = models.TextField("توضیحات", blank=True)
    status = models.CharField("وضعیت", max_length=12, choices=STATUS, default="pending")
    created = models.DateTimeField("تاریخ ثبت", auto_now_add=True)

    class Meta:
        ordering = ["-created"]
        verbose_name = "سفارش"
        verbose_name_plural = "سفارش‌ها"

    def __str__(self):
        return f"سفارش {self.code} - {self.full_name}"

    @property
    def total(self):
        return sum(item.total for item in self.items.all())


class OrderItem(models.Model):
    order = models.ForeignKey(Order, on_delete=models.CASCADE, related_name="items")
    product = models.ForeignKey(Product, on_delete=models.PROTECT, related_name="order_items")
    price = models.PositiveBigIntegerField("قیمت واحد")
    quantity = models.PositiveIntegerField("تعداد", default=1)

    class Meta:
        verbose_name = "آیتم سفارش"
        verbose_name_plural = "آیتم‌های سفارش"

    @property
    def total(self):
        return self.price * self.quantity

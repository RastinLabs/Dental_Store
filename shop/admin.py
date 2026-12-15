from django.contrib import admin

from .models import Brand, Category, Order, OrderItem, Product, ProductImage, ProductSpec


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ("name", "parent", "order", "is_active")
    list_editable = ("order", "is_active")
    list_filter = ("is_active", "parent")
    search_fields = ("name",)


@admin.register(Brand)
class BrandAdmin(admin.ModelAdmin):
    list_display = ("name", "country")
    search_fields = ("name",)


class ProductImageInline(admin.TabularInline):
    model = ProductImage
    extra = 1


class ProductSpecInline(admin.TabularInline):
    model = ProductSpec
    extra = 3


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ("name", "sku", "category", "brand", "price", "stock", "is_featured", "is_active")
    list_editable = ("price", "stock", "is_featured", "is_active")
    list_filter = ("category", "brand", "is_featured", "is_active")
    search_fields = ("name", "sku", "short_description")
    inlines = [ProductSpecInline, ProductImageInline]


class OrderItemInline(admin.TabularInline):
    model = OrderItem
    extra = 0
    raw_id_fields = ("product",)


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ("code", "full_name", "phone", "city", "status", "created")
    list_filter = ("status", "created")
    list_editable = ("status",)
    search_fields = ("code", "full_name", "phone", "clinic_name")
    inlines = [OrderItemInline]

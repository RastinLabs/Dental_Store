from django import template

register = template.Library()

_FA = str.maketrans("0123456789", "۰۱۲۳۴۵۶۷۸۹")


@register.filter
def fa_num(value):
    """تبدیل ارقام به فارسی."""
    return str(value).translate(_FA)


@register.filter
def toman(value):
    """قیمت با جداکننده هزارگان و ارقام فارسی."""
    try:
        return f"{int(value):,}".translate(_FA).replace(",", "٬")
    except (TypeError, ValueError):
        return value


@register.simple_tag(takes_context=True)
def query_replace(context, **kwargs):
    """ساخت query string با حفظ فیلترهای فعلی (برای صفحه‌بندی و مرتب‌سازی)."""
    params = context["request"].GET.copy()
    for key, value in kwargs.items():
        if value in (None, ""):
            params.pop(key, None)
        else:
            params[key] = value
    return params.urlencode()

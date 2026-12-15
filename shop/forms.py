from django import forms

from .models import Order


class CheckoutForm(forms.ModelForm):
    class Meta:
        model = Order
        fields = ["full_name", "clinic_name", "phone", "city", "address", "postal_code", "note"]
        widgets = {
            "full_name": forms.TextInput(attrs={"placeholder": "نام و نام خانوادگی"}),
            "clinic_name": forms.TextInput(attrs={"placeholder": "نام مطب یا کلینیک (اختیاری)"}),
            "phone": forms.TextInput(attrs={"placeholder": "شماره موبایل", "dir": "ltr", "inputmode": "tel"}),
            "city": forms.TextInput(attrs={"placeholder": "شهر"}),
            "address": forms.Textarea(attrs={"placeholder": "آدرس کامل", "rows": 3}),
            "postal_code": forms.TextInput(attrs={"placeholder": "کد پستی", "dir": "ltr"}),
            "note": forms.Textarea(attrs={"placeholder": "توضیحات (اختیاری)", "rows": 2}),
        }

from django import forms

from .models import ContactMessage


class ContactForm(forms.ModelForm):
    class Meta:
        model = ContactMessage
        fields = ["name", "phone", "email", "subject", "message"]
        widgets = {
            "name": forms.TextInput(attrs={"placeholder": "نام و نام خانوادگی"}),
            "phone": forms.TextInput(attrs={"placeholder": "۰۹۱۲۱۲۳۴۵۶۷", "inputmode": "tel", "dir": "ltr"}),
            "email": forms.EmailInput(attrs={"placeholder": "ایمیل (اختیاری)", "dir": "ltr"}),
            "subject": forms.TextInput(attrs={"placeholder": "موضوع پیام"}),
            "message": forms.Textarea(attrs={"placeholder": "پیام شما", "rows": 5}),
        }

# دنتالاین — فروشگاه تجهیزات دندان‌پزشکی (Django)

## اجرا در PyCharm
```bash
python -m venv .venv && source .venv/bin/activate     # ویندوز: .venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py seed_demo          # داده‌ی نمونه (اختیاری)
python manage.py createsuperuser
python manage.py runserver
```
- سایت: http://127.0.0.1:8000/
- پنل مدیریت: http://127.0.0.1:8000/admin/

## ساختار
- `config/` تنظیمات و URL اصلی (نام و تلفن سایت در `settings.py` انتهای فایل)
- `core/` خانه، درباره ما، تماس با ما، سوالات متداول
- `shop/` دسته‌بندی چندسطحی، برند، محصول، فیلتر/جستجو، سبد خرید، ثبت سفارش
- `blog/` مجله‌ی دانایی
- `templates/` و `static/` قالب‌ها و CSS/JS (RTL، فونت وزیرمتن)

## نکات
- درگاه پرداخت اضافه نشده؛ سفارش با وضعیت «در انتظار پرداخت» ثبت می‌شود (محل اتصال: `shop/views.py → checkout`).
- برای انتشار: `DJANGO_DEBUG=0`، `DJANGO_SECRET_KEY` و `DJANGO_ALLOWED_HOSTS` را تنظیم و `collectstatic` اجرا کنید.
- محتوای مقاله‌ها در ادمین به‌صورت HTML ذخیره می‌شود (فقط مدیران دسترسی دارند).

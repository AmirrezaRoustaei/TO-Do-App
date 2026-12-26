# Daily Planner — Phase 3 (v1.1.0)

برنامه مدیریت وظایف با Django، SQLite و رابط کاربری JavaScript. این نسخه قابلیت اولویت وظایف را اضافه می‌کند.


## اعضای گروه امیررضا روستائی
-امیررضا روستائی: مدیر گروه و توسعه دهنده فرانت‌اند و همچنین بک اند پروژه


## قابلیت‌ها
- ایجاد، مشاهده، ویرایش و حذف وظایف
- تغییر وضعیت انجام‌شده/انجام‌نشده
- فیلتر وظایف
- اولویت‌های `Low`، `Medium` و `High`
- مقدار پیش‌فرض اولویت `Medium`؛ وظایف موجود نیز با migration مقدار Medium دریافت می‌کنند
- اعتبارسنجی سمت سرور و ذخیره‌سازی در SQLite از طریق API

## اجرا در Windows / PowerShell
```powershell
py -m venv .venv
.venv\Scripts\activate
py -m pip install -r requirements.txt
py manage.py migrate
py manage.py runserver
```
مرورگر: http://127.0.0.1:8000/

## آزمون‌ها
```powershell
py manage.py check
py manage.py test tasks
```
آزمون‌ها از دیتابیس موقت استفاده می‌کنند. برای بررسی دستی UI، یک وظیفه با اولویت High ایجاد یا ویرایش کنید و نمایش آن را در فهرست بررسی کنید.

## API
- GET/POST `/api/tasks/`
- GET/PUT/PATCH/DELETE `/api/tasks/<id>/`
- فیلد `priority` مقادیر `Low`، `Medium` یا `High` را می‌پذیرد.
- در صورت حذف فیلد priority، مقدار `Medium` اعمال می‌شود.

## Migration و حفظ داده‌های قبلی
فایل `tasks/migrations/0002_task_priority.py` فیلد جدید را با default برابر `Medium` اضافه می‌کند؛ بنابراین ردیف‌های قبلی در دیتابیس حذف نمی‌شوند و مقدار اولویت آن‌ها Medium خواهد شد. پیش از اجرای migration روی دیتابیس واقعی، از `db.sqlite3` نسخه پشتیبان تهیه کنید.

## ساختار
`tasks/models.py`: مدل داده؛ `validators.py`: اعتبارسنجی؛ `views.py`: API؛ `tests.py`: آزمون‌های خودکار؛ `migrations/`: تغییرات schema؛ `templates/` و `static/`: رابط کاربری؛ `docs/`: مستندات فاز سوم.

## نکته استقرار
`SECRET_KEY` و `DEBUG` فعلی صرفاً برای توسعه محلی‌اند. پیش از انتشار عمومی، کلید محرمانه را از متغیر محیطی بخوانید، DEBUG را خاموش و تنظیمات امنیتی production را اعمال کنید.

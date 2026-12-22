# Smart Paper Analyzer

دستیار تحلیل و خلاصه‌سازی مقالات علمی با رابط Vue 3 و Vite و Backend مبتنی بر Django REST Framework.

## اجرای پروژه با Docker

### پیش‌نیازها
- Docker Desktop و Docker Compose v2
- در Windows، فعال بودن WSL 2 توصیه می‌شود.

### راه‌اندازی اولیه

در مسیر اصلی Repository:

```powershell
Copy-Item .env.example .env
Copy-Item backend/.env.example backend/.env
docker compose up --build -d
```

پس از آماده‌شدن سرویس‌ها:

- Frontend: http://localhost:5173
- Backend health: http://localhost:8000/api/health/
- Django Admin: http://localhost:8000/admin/

اگر پورت‌های پیش‌فرض اشغال باشند، مقدارهای `BACKEND_PORT`، `FRONTEND_PORT`، `POSTGRES_PORT` و `REDIS_PORT` را در فایل ریشه `.env` تغییر دهید.

### دستورات کاربردی

```powershell
# مشاهده وضعیت سرویس‌ها
docker compose ps

# مشاهده لاگ Backend و Celery
docker compose logs -f backend
docker compose logs -f celery-worker

# اجرای تست‌های Backend
docker compose exec backend pytest

# بررسی تنظیمات Django و Ruff
docker compose exec backend python manage.py check
docker compose exec backend ruff check .

# اعمال Migrationها
docker compose exec backend python manage.py migrate

# ساخت مدیر سامانه
docker compose exec backend python manage.py createsuperuser

# توقف سرویس‌ها؛ داده‌های Volume حفظ می‌شوند
docker compose down
```

برای جلوگیری از حذف تصادفی داده‌ها، دستور حذف Volumeها در راهنمای روزمره قرار داده نشده است.

## ساختار Backend

- `accounts`: ثبت‌نام، پروفایل کاربر و JWT
- `papers`: دریافت PDF/متن، استخراج متن، مالکیت و مدیریت مقاله
- `analysis`: مدل تحلیل، قرارداد خروجی پنج‌بخشی و چرخه وضعیت
- `ai_engine`: لایه Provider، پرامپت و قرارداد اتصال مدل
- `config`: تنظیمات محیطی، URLها و Celery

مستندات API در [backend/API.md](backend/API.md) قرار دارد.

## وضعیت قابلیت‌ها

- ثبت‌نام و احراز هویت JWT پیاده‌سازی شده‌اند.
- دریافت مقاله متنی و PDF، محدودیت حجم، استخراج PDF و جداسازی داده‌ها بر اساس مالک پیاده‌سازی شده‌اند.
- درخواست تحلیل و مدل ذخیره‌سازی نتیجه پنج‌بخشی آماده شده است.
- اتصال واقعی GapGPT هنوز فعال نیست؛ endpoint، روش احراز هویت و ساختار درخواست/پاسخ باید با مستندات رسمی تأیید شود. تا آن زمان API تحلیل پاسخ 503 شفاف می‌دهد و نتیجه ساختگی تولید نمی‌کند.
- رابط کاربری فعلی هنوز به endpointهای Backend متصل نشده و مرحله بعدی، اتصال Frontend به قرارداد API مستندشده است.
- OCR برای PDFهای اسکن‌شده در محدوده این نسخه نیست.

## متغیرهای محیطی و امنیت

- فایل ریشه `.env` برای پورت‌ها و تنظیمات Docker Compose است.
- فایل `backend/.env` برای کلید Django، دیتابیس، Redis و کلیدهای Provider است.
- کلیدهای API را در Frontend یا متغیرهای دارای پیشوند `VITE_` قرار ندهید.
- مقادیر پیش‌فرض PostgreSQL صرفاً برای توسعه محلی هستند و باید پیش از استقرار عمومی تغییر کنند.

## بررسی خودکار

GitHub Actions بررسی‌های Django، Ruff، pytest، QA فرانت‌اند، Build و Docker Compose را اجرا می‌کند.

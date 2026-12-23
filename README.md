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

### راه‌اندازی حساب کاربری و ایمیل

در محیط توسعه، ایمیل‌ها با backend کنسولی در لاگ سرویس Backend چاپ می‌شوند. پس از ثبت‌نام، برای مشاهده کد شش‌رقمی تأیید ایمیل:

```powershell
docker compose logs -f backend
```

برای ارسال واقعی ایمیل، فایل `backend/.env` را باز کنید و تنظیمات `EMAIL_BACKEND`، `EMAIL_HOST`، `EMAIL_PORT`، `EMAIL_USE_TLS` یا `EMAIL_USE_SSL`، `EMAIL_HOST_USER`، `EMAIL_HOST_PASSWORD` و `DEFAULT_FROM_EMAIL` را مطابق سرویس SMTP خود تکمیل کنید. رمز SMTP را در گفتگو یا GitHub قرار ندهید. پس از تغییر تنظیمات، Backend را بازسازی/راه‌اندازی مجدد کنید.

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

- `accounts`: ثبت‌نام، تأیید ایمیل با OTP، پروفایل کاربر و JWT
- `papers`: دریافت PDF/متن، استخراج متن، مالکیت و مدیریت مقاله
- `analysis`: مدل تحلیل، قرارداد خروجی پنج‌بخشی و چرخه وضعیت
- `ai_engine`: لایه Provider، پرامپت و قرارداد اتصال مدل
- `config`: تنظیمات محیطی، URLها و Celery

مستندات API در [backend/API.md](backend/API.md) قرار دارد.

## وضعیت قابلیت‌ها

- ثبت‌نام با ایمیل، تأیید OTP، ورود با ایمیل یا نام کاربری، JWT refresh و مسیرهای محافظت‌شده پیاده‌سازی شده‌اند.
- دریافت مقاله متنی و PDF، محدودیت حجم، استخراج PDF و جداسازی داده‌ها بر اساس مالک پیاده‌سازی شده‌اند.
- داشبورد و تاریخچه از API واقعی دریافت داده می‌کنند؛ فرم مقاله نیز داده را ثبت و درخواست تحلیل را به API ارسال می‌کند.
- صفحه نتیجه، وضعیت و خروجی واقعی پنج‌بخشی را از Backend می‌خواند؛ نتیجه ساختگی در رابط نمایش داده نمی‌شود.
- اتصال Gemini از طریق SDK رسمی Google GenAI و Interactions API با خروجی JSON ساختاریافته پیاده‌سازی شده است. برای فعال‌سازی، `AI_PROVIDER=gemini` و `GEMINI_API_KEY` را در `backend/.env` تنظیم کنید. مدل پیش‌فرض `gemini-helium` است و با `GEMINI_MODEL` قابل تغییر است. پاسخ قبل از ذخیره با قرارداد پنج‌بخشی Backend اعتبارسنجی می‌شود؛ کلید فقط در سمت سرور نگهداری می‌شود.
- ارسال واقعی ایمیل به تنظیم SMTP معتبر در `backend/.env` نیاز دارد؛ در توسعه می‌توان کد OTP را در لاگ Backend دید.
- OCR برای PDFهای اسکن‌شده در محدوده این نسخه نیست.

## متغیرهای محیطی و امنیت

- فایل ریشه `.env` برای پورت‌ها و تنظیمات Docker Compose است.
- فایل `backend/.env` برای کلید Django، دیتابیس، Redis، SMTP و کلیدهای Provider است.
- کلیدهای API و رمز SMTP را در Frontend یا متغیرهای دارای پیشوند `VITE_` قرار ندهید.
- مقادیر پیش‌فرض PostgreSQL صرفاً برای توسعه محلی هستند و باید پیش از استقرار عمومی تغییر کنند.
- کلید API را فقط در محیط Backend قرار دهید و هرگز آن را در گفتگو، Frontend یا GitHub منتشر نکنید.

## بررسی خودکار

GitHub Actions بررسی‌های Django، Ruff، pytest، QA فرانت‌اند، Build و Docker Compose را اجرا می‌کند.

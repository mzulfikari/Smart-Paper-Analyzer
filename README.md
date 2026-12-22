# Smart Paper Analyzer

دستیار هوشمند تحلیل و خلاصه‌سازی مقالات علمی با رابط کاربری Vue 3 و Vite و Backend مبتنی بر Django REST Framework.

## اجرای کامل پروژه با Docker

### پیش‌نیازها

- Docker Desktop به‌روز با Docker Compose v2
- فعال بودن WSL 2 در Windows (در صورت استفاده از Backend مبتنی بر WSL)

نیازی به نصب جداگانه Python، Node.js، PostgreSQL یا Redis برای اجرای نسخه Docker نیست.

### راه‌اندازی اولیه

در مسیر اصلی Repository:

```bash
cp .env.example .env
cp backend/.env.example backend/.env
docker compose up --build
```

در Windows PowerShell اگر دستور `cp` در دسترس نبود:

```powershell
Copy-Item .env.example .env
Copy-Item backend/.env.example backend/.env
docker compose up --build
```

پس از آماده‌شدن سرویس‌ها:

- Frontend: http://localhost:5173
- Backend health: http://localhost:8000/api/health/
- Django Admin: http://localhost:8000/admin/

Backend پس از سالم‌شدن PostgreSQL و Redis، Migrationها را اجرا می‌کند و سپس سرور توسعه را بالا می‌آورد. Celery Worker پس از سالم‌شدن Backend و Redis شروع به کار می‌کند.

### دستورات کاربردی

```bash
# اجرای سرویس‌ها در پس‌زمینه
docker compose up --build -d

# مشاهده وضعیت و Healthcheck سرویس‌ها
docker compose ps

# مشاهده همه Logها
docker compose logs -f

# مشاهده Log یک سرویس
docker compose logs -f backend
docker compose logs -f celery-worker
docker compose logs -f redis

# اجرای تست‌های Backend
docker compose exec backend pytest

# اجرای بررسی‌های Django و Ruff
docker compose exec backend python manage.py check
docker compose exec backend ruff check .

# توقف سرویس‌ها (اطلاعات Volumeها حفظ می‌شود)
docker compose down

# توقف و حذف داده‌های محلی PostgreSQL و Redis
# هشدار: این دستور داده‌های ذخیره‌شده در Volumeها را نیز حذف می‌کند.
docker compose down -v
```

### سرویس‌ها

| سرویس | کاربرد |
|---|---|
| frontend | Vue 3 + Vite development server |
| backend | Django REST API و اجرای Migration |
| db | PostgreSQL |
| redis | Celery broker و result backend |
| celery-worker | اجرای وظایف پس‌زمینه |

داده‌های PostgreSQL و Redis در Volumeهای Docker نگهداری می‌شوند. سورس Frontend و Backend نیز در محیط توسعه Mount شده است تا تغییرات کد بدون Build مجدد قابل مشاهده باشند.

### متغیرهای محیطی

- فایل اصلی `.env` مقادیر Compose و پورت‌ها را نگه می‌دارد.
- فایل `backend/.env` تنظیمات محرمانه و اختصاصی Backend مانند `DJANGO_SECRET_KEY` و `GAPGPT_API_KEY` را نگه می‌دارد.
- هیچ API Key یا اطلاعات محرمانه‌ای را در متغیرهای دارای پیشوند `VITE_` قرار ندهید؛ این مقادیر در خروجی مرورگر قابل مشاهده‌اند.
- مقادیر پیش‌فرض PostgreSQL در فایل نمونه صرفاً برای توسعه محلی هستند و برای محیط اشتراکی یا Production باید تغییر کنند.

## اجرای دستی بدون Docker

### Frontend

نیازمند Node.js نسخه 22 و npm:

```bash
npm ci
cp .env.example .env
npm run dev
```

### Backend

نیازمند Python 3.12:

```bash
cd backend
python -m venv .venv
# Windows:
.venv\Scripts\activate
# Linux/macOS:
source .venv/bin/activate
python -m pip install -r requirements/development.txt
cp .env.example .env
python manage.py check
python manage.py migrate
python manage.py runserver
```

در اجرای دستی، برای استفاده از PostgreSQL و Redis باید سرویس‌ها جداگانه اجرا شوند و URLهای اتصال در `backend/.env` متناسب با محیط میزبان تنظیم شوند.

## وضعیت قابلیت‌ها

ساختار پایه Backend، احراز هویت JWT، تنظیمات Celery و زیرساخت Docker آماده‌سازی شده‌اند. اتصال واقعی رابط کاربری به API، مدل‌های دامنه مقالات و تحلیل، پردازش PDF و اتصال Provider هوش مصنوعی GapGPT هنوز در مراحل بعدی توسعه قرار دارند.

## بررسی خودکار

GitHub Actions بررسی‌های Backend (Django check، Ruff و pytest) و Frontend (Source QA و Production Build) را اجرا می‌کند.

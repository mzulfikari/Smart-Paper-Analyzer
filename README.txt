Smart Paper Analyzer - Frontend Patch

این بسته فقط فایل‌های جدید/جایگزین‌شونده را دارد و یک پروژه کامل نیست.

روش اعمال:
1) از پوشه فعلی پروژه خود یک نسخه پشتیبان بگیر.
2) محتویات پوشه smart-paper-analyzer-patch را در ریشه پروژه F:\smart-paper-analyzer استخراج کن و اجازه بده فایل‌های هم‌نام جایگزین شوند.
3) از ریشه پروژه اجرا کن:
   npm run build
   npm run dev

فایل‌های اضافه‌شده:
- src/composables/useTheme.js
- src/views/Settings.vue

فایل‌های جایگزین‌شده:
- index.html
- src/main.js
- src/App.vue
- src/components/Sidebar.vue
- src/components/Header.vue
- src/router/index.js
- src/assets/styles/main.css

نکات:
- تم، رنگ تأکیدی، اندازه فونت، تراکم، زبان رابط و ترجیحات تحلیل در LocalStorage ذخیره می‌شوند.
- تنظیمات تحلیل فعلاً فقط در مرورگر ذخیره می‌شوند و تا زمان تعریف API در Backend روی مدل هوش مصنوعی اعمال نمی‌شوند.
- بخش حساب کاربری عمداً غیرفعال و با توضیح مشخص شده، چون احراز هویت Django هنوز پیاده‌سازی نشده است.
- داده‌های نمایشی موجود در Dashboard و AnalysisResult هنوز نمونه هستند و در این Patch به داده واقعی تبدیل نشده‌اند.
- فایل‌های package.json و lockfile تغییر نکرده‌اند و وابستگی جدیدی اضافه نشده است.

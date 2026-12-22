<script setup>
import { Check, RotateCcw, Sun, Moon, Monitor, Palette, Languages, BrainCircuit, UserRound, ShieldCheck, Info } from 'lucide-vue-next'
import { useTheme } from '../composables/useTheme'

const { preferences, update, reset } = useTheme()
const themeOptions = [
  { value: 'light', label: 'روشن', hint: 'پس‌زمینه روشن و خوانا', icon: Sun },
  { value: 'dark', label: 'تاریک', hint: 'مناسب محیط کم‌نور', icon: Moon },
  { value: 'system', label: 'مطابق دستگاه', hint: 'هماهنگ با تنظیمات سیستم', icon: Monitor },
]
const accents = [
  { value: 'blue', label: 'آبی پژوهشی', color: '#3569bd' },
  { value: 'indigo', label: 'نیلی', color: '#6256c8' },
  { value: 'teal', label: 'سبزآبی', color: '#168a8a' },
]
</script>

<template>
  <div class="settings-page">
    <div class="page-intro settings-intro">
      <span class="eyebrow"><Palette :size="16" /> شخصی‌سازی محیط کار</span>
      <div class="settings-title-row"><div><h1>تنظیمات</h1><p>محیط پژوهشی و نحوه نمایش تحلیل‌ها را مطابق نیاز خود تنظیم کنید.</p></div>
        <button class="secondary-button reset-button" @click="reset"><RotateCcw :size="16" /> بازنشانی تنظیمات</button>
      </div>
    </div>

    <div class="settings-layout">
      <nav class="settings-nav" aria-label="دسته‌بندی تنظیمات">
        <a href="#appearance"><Palette :size="17" /> ظاهر و نمایش</a>
        <a href="#language"><Languages :size="17" /> زبان و منطقه</a>
        <a href="#analysis"><BrainCircuit :size="17" /> تنظیمات تحلیل</a>
        <a href="#account"><UserRound :size="17" /> حساب کاربری</a>
      </nav>

      <div class="settings-content">
        <section id="appearance" class="settings-card">
          <div class="settings-section-heading"><div class="settings-heading-icon"><Palette :size="20" /></div><div><h2>ظاهر و نمایش</h2><p>ظاهر محیط را برای مطالعه راحت‌تر شخصی‌سازی کنید.</p></div></div>
          <div class="setting-row setting-row-block"><div class="setting-copy"><strong>پوسته برنامه</strong><span>حالت نمایش موردنظر خود را انتخاب کنید.</span></div>
            <div class="theme-options"><button v-for="option in themeOptions" :key="option.value" class="theme-option" :class="{ selected: preferences.theme === option.value }" @click="update('theme', option.value)"><component :is="option.icon" :size="21" /><strong>{{ option.label }}</strong><small>{{ option.hint }}</small><Check v-if="preferences.theme === option.value" class="option-check" :size="16" /></button></div>
          </div>
          <div class="setting-row"><div class="setting-copy"><strong>رنگ تأکیدی</strong><span>برای دکمه‌ها و عناصر فعال.</span></div><div class="accent-options"><button v-for="accent in accents" :key="accent.value" class="accent-option" :class="{ selected: preferences.accent === accent.value }" :aria-label="accent.label" :title="accent.label" :style="{ '--swatch': accent.color }" @click="update('accent', accent.value)"><Check v-if="preferences.accent === accent.value" :size="16" /></button></div></div>
          <div class="setting-row"><div class="setting-copy"><strong>اندازه نوشته‌ها</strong><span>خوانایی متن در همه صفحات.</span></div><select v-model="preferences.fontScale" class="settings-select"><option value="compact">کوچک</option><option value="normal">معمولی</option><option value="large">درشت</option></select></div>
          <div class="setting-row"><div class="setting-copy"><strong>تراکم محتوا</strong><span>فاصله میان کارت‌ها و بخش‌ها.</span></div><select v-model="preferences.density" class="settings-select"><option value="comfortable">راحت</option><option value="compact">فشرده</option></select></div>
        </section>

        <section id="language" class="settings-card">
          <div class="settings-section-heading"><div class="settings-heading-icon"><Languages :size="20" /></div><div><h2>زبان و منطقه</h2><p>زبان محیط و زبان پیش‌فرض مقالات را مشخص کنید.</p></div></div>
          <div class="setting-row"><div class="setting-copy"><strong>زبان رابط کاربری</strong><span>زبان فعلی رابط فارسی است.</span></div><select v-model="preferences.language" class="settings-select"><option value="fa">فارسی</option><option value="en">English (آزمایشی)</option></select></div>
          <div class="setting-row"><div class="setting-copy"><strong>زبان پیش‌فرض تحلیل</strong><span>در صورت انتخاب خودکار، زبان متن تشخیص داده می‌شود.</span></div><select v-model="preferences.analysisLanguage" class="settings-select"><option value="auto">تشخیص خودکار</option><option value="fa">فارسی</option><option value="en">انگلیسی</option></select></div>
        </section>

        <section id="analysis" class="settings-card">
          <div class="settings-section-heading"><div class="settings-heading-icon"><BrainCircuit :size="20" /></div><div><h2>تنظیمات تحلیل هوشمند</h2><p>ترجیحات خروجی تحلیل مقاله را مشخص کنید.</p></div></div>
          <div class="setting-row"><div class="setting-copy"><strong>سطح جزئیات خروجی</strong><span>میزان توضیح در پنج بخش تحلیل.</span></div><select v-model="preferences.detailLevel" class="settings-select"><option value="concise">خلاصه</option><option value="balanced">متعادل</option><option value="detailed">با جزئیات</option></select></div>
          <div class="setting-row"><div class="setting-copy"><strong>نمایش شواهد مقاله</strong><span>نقل‌قول یا بخش مرتبط از متن منبع نمایش داده شود.</span></div><label class="switch-control"><input v-model="preferences.showEvidence" type="checkbox"><span></span></label></div>
          <div class="setting-row"><div class="setting-copy"><strong>نمایش شماره صفحه</strong><span>شماره صفحه کنار شواهد درج شود، در صورت دسترس بودن.</span></div><label class="switch-control"><input v-model="preferences.showPageNumbers" type="checkbox"><span></span></label></div>
          <div class="settings-notice"><Info :size="18" /><span>این گزینه‌ها فعلاً در مرورگر ذخیره می‌شوند. اعمال آن‌ها روی پردازش هوش مصنوعی پس از اتصال Backend و تعریف قرارداد API فعال خواهد شد.</span></div>
        </section>

        <section id="account" class="settings-card">
          <div class="settings-section-heading"><div class="settings-heading-icon"><UserRound :size="20" /></div><div><h2>حساب کاربری و امنیت</h2><p>بخش مدیریت حساب برای نسخه بعدی آماده شده است.</p></div></div>
          <div class="account-placeholder"><div class="account-placeholder-icon"><ShieldCheck :size="23" /></div><div><strong>مدیریت حساب هنوز فعال نشده است</strong><p>پس از پیاده‌سازی احراز هویت در Django، پروفایل، تغییر رمز عبور و نشست‌های فعال در این بخش قرار می‌گیرند.</p></div></div>
        </section>
        <div class="settings-footnote"><Check :size="15" /> تغییرات ظاهری به‌صورت خودکار در همین مرورگر ذخیره می‌شوند.</div>
      </div>
    </div>
  </div>
</template>

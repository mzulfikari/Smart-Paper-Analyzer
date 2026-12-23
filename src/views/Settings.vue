<script setup>
import { nextTick, ref, watch } from 'vue'
import {
  Check,
  RotateCcw,
  Sun,
  Moon,
  Monitor,
  Palette,
  Languages,
  BrainCircuit,
  UserRound,
  ShieldCheck,
  Info,
  Type,
  Rows3,
} from 'lucide-vue-next'
import { useTheme } from '../composables/useTheme'
import { useRouter } from 'vue-router'
import { authState, signOut } from '../services/auth'

const { preferences, update, reset } = useTheme()
const router = useRouter()

async function logout() {
  await signOut()
  await router.replace({ name: 'login' })
}
const showResetConfirm = ref(false)
const resetTrigger = ref(null)
const resetCancelButton = ref(null)

watch(showResetConfirm, async (isOpen) => {
  await nextTick()
  ;(isOpen ? resetCancelButton : resetTrigger).value?.focus()
})

function confirmReset() {
  reset()
  showResetConfirm.value = false
}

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
      <div class="settings-title-row">
        <div>
          <h1>تنظیمات</h1>
          <p>ظاهر محیط پژوهشی و نحوه نمایش تحلیل‌ها را مطابق نیاز خود تنظیم کنید.</p>
        </div>
        <button ref="resetTrigger" class="secondary-button reset-button" type="button" @click="showResetConfirm = true">
          <RotateCcw :size="16" />
          بازنشانی تنظیمات
        </button>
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
        <section id="appearance" class="settings-card" aria-labelledby="appearance-title">
          <div class="settings-section-heading">
            <div class="settings-heading-icon"><Palette :size="20" /></div>
            <div>
              <h2 id="appearance-title">ظاهر و نمایش</h2>
              <p>ظاهر محیط را برای مطالعه راحت‌تر شخصی‌سازی کنید.</p>
            </div>
          </div>

          <div class="setting-row setting-row-block">
            <div class="setting-copy">
              <strong>پوسته برنامه</strong>
              <span>حالت نمایش موردنظر خود را انتخاب کنید.</span>
            </div>
            <div class="theme-options">
              <button
                v-for="option in themeOptions"
                :key="option.value"
                class="theme-option"
                :class="{ selected: preferences.theme === option.value }"
                type="button"
                :aria-pressed="preferences.theme === option.value"
                @click="update('theme', option.value)"
              >
                <component :is="option.icon" :size="21" aria-hidden="true" />
                <strong>{{ option.label }}</strong>
                <small>{{ option.hint }}</small>
                <Check v-if="preferences.theme === option.value" class="option-check" :size="16" />
              </button>
            </div>
          </div>

          <div class="setting-row">
            <div class="setting-copy">
              <strong>رنگ تأکیدی</strong>
              <span>برای دکمه‌ها و عناصر فعال.</span>
            </div>
            <div class="accent-options" role="group" aria-label="انتخاب رنگ تأکیدی">
              <button
                v-for="accent in accents"
                :key="accent.value"
                class="accent-option"
                :class="{ selected: preferences.accent === accent.value }"
                type="button"
                :aria-label="accent.label"
                :aria-pressed="preferences.accent === accent.value"
                :title="accent.label"
                :style="{ '--swatch': accent.color }"
                @click="update('accent', accent.value)"
              >
                <Check v-if="preferences.accent === accent.value" :size="16" />
              </button>
            </div>
          </div>

          <div class="setting-row">
            <div class="setting-copy">
              <strong><Type :size="15" /> اندازه نوشته‌ها</strong>
              <span>اندازه متن در تمام صفحات برنامه تغییر می‌کند.</span>
            </div>
            <select v-model="preferences.fontScale" class="settings-select" aria-label="اندازه نوشته‌ها">
              <option value="compact">کوچک</option>
              <option value="normal">معمولی</option>
              <option value="large">درشت</option>
            </select>
          </div>

          <div class="setting-row">
            <div class="setting-copy">
              <strong><Rows3 :size="15" /> تراکم محتوا</strong>
              <span>فاصله و فضای داخلی کارت‌ها را تنظیم کنید.</span>
            </div>
            <select v-model="preferences.density" class="settings-select" aria-label="تراکم محتوا">
              <option value="comfortable">راحت</option>
              <option value="compact">فشرده</option>
            </select>
          </div>
        </section>

        <section id="language" class="settings-card" aria-labelledby="language-title">
          <div class="settings-section-heading">
            <div class="settings-heading-icon"><Languages :size="20" /></div>
            <div>
              <h2 id="language-title">زبان و منطقه</h2>
              <p>زبان رابط و زبان پیش‌فرض مقالات را مشخص کنید.</p>
            </div>
          </div>
          <div class="setting-row">
            <div class="setting-copy">
              <strong>زبان رابط کاربری</strong>
              <span>نسخه فعلی برنامه به‌طور کامل به زبان فارسی ارائه می‌شود.</span>
            </div>
            <select class="settings-select" value="fa" aria-label="زبان رابط کاربری" disabled>
              <option value="fa">فارسی</option>
              <option value="en" disabled>انگلیسی — به‌زودی</option>
            </select>
          </div>
          <div class="setting-row">
            <div class="setting-copy">
              <strong>زبان پیش‌فرض تحلیل</strong>
              <span>در حالت خودکار، زبان متن مقاله برای تحلیل تشخیص داده می‌شود.</span>
            </div>
            <select
              v-model="preferences.analysisLanguage"
              class="settings-select"
              aria-label="زبان پیش‌فرض تحلیل"
            >
              <option value="auto">تشخیص خودکار</option>
              <option value="fa">فارسی</option>
              <option value="en">انگلیسی</option>
            </select>
          </div>
        </section>

        <section id="analysis" class="settings-card" aria-labelledby="analysis-title">
          <div class="settings-section-heading">
            <div class="settings-heading-icon"><BrainCircuit :size="20" /></div>
            <div>
              <h2 id="analysis-title">تنظیمات تحلیل هوشمند</h2>
              <p>ترجیحات خروجی ساختاریافته مقاله را مشخص کنید.</p>
            </div>
          </div>

          <div class="setting-row">
            <div class="setting-copy">
              <strong>سطح جزئیات خروجی</strong>
              <span>میزان توضیح در پنج بخش اصلی تحلیل.</span>
            </div>
            <select v-model="preferences.detailLevel" class="settings-select" aria-label="سطح جزئیات خروجی">
              <option value="concise">خلاصه</option>
              <option value="balanced">متعادل</option>
              <option value="detailed">با جزئیات</option>
            </select>
          </div>

          <div class="setting-row">
            <div class="setting-copy">
              <strong>نمایش شواهد مقاله</strong>
              <span>نقل‌قول یا بخش مرتبط از متن منبع نمایش داده شود.</span>
            </div>
            <label class="switch-control">
              <input v-model="preferences.showEvidence" type="checkbox" aria-label="نمایش شواهد مقاله">
              <span aria-hidden="true"></span>
            </label>
          </div>

          <div class="setting-row">
            <div class="setting-copy">
              <strong>نمایش شماره صفحه</strong>
              <span>در صورت دسترس بودن، شماره صفحه کنار شواهد درج شود.</span>
            </div>
            <label class="switch-control">
              <input v-model="preferences.showPageNumbers" type="checkbox" aria-label="نمایش شماره صفحه">
              <span aria-hidden="true"></span>
            </label>
          </div>

          <div class="settings-notice">
            <Info :size="18" />
            <span>
              تنظیمات ظاهری بلافاصله اعمال و در همین مرورگر ذخیره می‌شوند.
              زبان پیش‌فرض تحلیل در درخواست مقاله اعمال می‌شود. سطح جزئیات در هر درخواست به Backend ارسال می‌شود. نمایش شواهد و شماره صفحه فقط نحوه نمایش گزارش ذخیره‌شده را در همین مرورگر کنترل می‌کند.
            </span>
          </div>
        </section>

        <section id="account" class="settings-card" aria-labelledby="account-title">
          <div class="settings-section-heading">
            <div class="settings-heading-icon"><UserRound :size="20" /></div>
            <div>
              <h2 id="account-title">حساب کاربری و امنیت</h2>
              <p>اطلاعات حساب تأییدشده و کنترل خروج از نشست فعلی.</p>
            </div>
          </div>
          <div class="account-placeholder">
            <div class="account-placeholder-icon"><ShieldCheck :size="23" /></div>
            <div>
              <strong>{{ [authState.user?.first_name, authState.user?.last_name].filter(Boolean).join(' ') || authState.user?.username }}</strong>
              <p>{{ authState.user?.email }} · حساب تأییدشده</p>
              <p>خروج از نشست فعلی، دسترسی این مرورگر به حساب را پاک می‌کند.</p>
              <button class="secondary-button" type="button" @click="logout">خروج از حساب</button>
            </div>
          </div>
        </section>

        <div class="settings-footnote" role="status" aria-live="polite">
          <Check :size="15" />
          تنظیمات ظاهری به‌صورت خودکار در همین مرورگر ذخیره می‌شوند.
        </div>
      </div>
    </div>

    <div
      v-if="showResetConfirm"
      class="settings-dialog-backdrop"
      role="presentation"
      @click.self="showResetConfirm = false"
      @keydown.esc="showResetConfirm = false"
    >
      <section
        class="settings-confirm-dialog"
        role="dialog"
        aria-modal="true"
        aria-labelledby="reset-dialog-title"
        aria-describedby="reset-dialog-description"
      >
        <div class="settings-confirm-icon"><RotateCcw :size="21" /></div>
        <h2 id="reset-dialog-title">بازنشانی تنظیمات؟</h2>
        <p id="reset-dialog-description">تمام ترجیحات ظاهری و تنظیمات تحلیل به مقادیر پیش‌فرض برمی‌گردند. این تغییر فقط روی همین مرورگر اعمال می‌شود.</p>
        <div class="settings-confirm-actions">
          <button ref="resetCancelButton" class="secondary-button" type="button" @click="showResetConfirm = false">انصراف</button>
          <button class="primary-button" type="button" @click="confirmReset">بازنشانی تنظیمات</button>
        </div>
      </section>
    </div>
  </div>
</template>


<script setup>
import { ref } from 'vue'
import { ArrowLeft, ArrowRight, FileText, Sparkles } from 'lucide-vue-next'
import FileUploader from '../components/FileUploader.vue'

const selectedFile = ref(null)
const articleText = ref('')
const language = ref('auto')
const title = ref('')

function handleFile(file) {
  selectedFile.value = file
}

function startAnalysis() {
  if (!selectedFile.value && !articleText.value.trim()) {
    alert('ابتدا فایل PDF یا متن مقاله را وارد کنید.')
    return
  }

  alert('رابط آماده است. در مرحله بعد اتصال به Backend را پیاده‌سازی می‌کنیم.')
}
</script>

<template>
  <div class="form-page">
    <div class="page-intro">
      <span class="eyebrow"><Sparkles :size="15" /> تحلیل هوشمند</span>
      <h1>تحلیل مقاله جدید</h1>
      <p>مقاله علمی خود را وارد کنید تا تحلیل ساختاریافته آن آماده شود.</p>
    </div>

    <div class="form-layout">
      <section class="form-main-card">
        <div class="form-section-title">
          <div class="number-badge">۱</div>
          <div>
            <h2>اطلاعات مقاله</h2>
            <p>عنوان و زبان مقاله را مشخص کنید.</p>
          </div>
        </div>

        <label class="field-label">عنوان مقاله (اختیاری)</label>
        <input
          v-model="title"
          class="form-input"
          placeholder="عنوان مقاله را وارد کنید..."
        />

        <label class="field-label">زبان مقاله</label>
        <select v-model="language" class="form-input">
          <option value="auto">تشخیص خودکار</option>
          <option value="fa">فارسی</option>
          <option value="en">انگلیسی</option>
        </select>

        <div class="form-divider"></div>

        <div class="form-section-title">
          <div class="number-badge">۲</div>
          <div>
            <h2>محتوای مقاله</h2>
            <p>فایل PDF را بارگذاری کنید یا متن مقاله را وارد کنید.</p>
          </div>
        </div>

        <FileUploader
          @file-selected="handleFile"
          @text-changed="articleText = $event"
        />

        <div class="form-actions">
          <RouterLink to="/" class="secondary-button">
            <ArrowRight :size="17" />
            بازگشت
          </RouterLink>

          <button class="primary-button" @click="startAnalysis">
            شروع تحلیل
            <ArrowLeft :size="18" />
          </button>
        </div>
      </section>

      <aside class="analysis-info-card">
        <div class="info-icon"><FileText :size="23" /></div>
        <h3>چه چیزی دریافت می‌کنید؟</h3>
        <p>مقاله شما در پنج بخش اصلی بررسی می‌شود:</p>

        <ul>
          <li>مسئله پژوهش</li>
          <li>اهداف پژوهش</li>
          <li>روش‌شناسی</li>
          <li>یافته‌های اصلی</li>
          <li>محدودیت‌های پژوهش</li>
        </ul>

        <div class="info-note">
          <Sparkles :size="17" />
          <span>خروجی تحلیل همراه با شواهد استخراج‌شده از مقاله خواهد بود.</span>
        </div>
      </aside>
    </div>
  </div>
</template>

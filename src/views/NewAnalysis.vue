<script setup>
import { ref } from 'vue'
import { ArrowLeft, ArrowRight, FileText, Sparkles, AlertCircle, Info } from 'lucide-vue-next'
import FileUploader from '../components/FileUploader.vue'

const selectedFile = ref(null)
const articleText = ref('')
const language = ref('auto')
const title = ref('')
const statusMessage = ref('')
const messageType = ref('info')

function handleFile(file) {
  selectedFile.value = file
  if (file) articleText.value = ''
  statusMessage.value = ''
}

function handleText(value) {
  articleText.value = value
  if (value.trim()) selectedFile.value = null
  statusMessage.value = ''
}

function handleFileError(message) {
  statusMessage.value = message
  messageType.value = 'error'
}

function startAnalysis() {
  if (!selectedFile.value && !articleText.value.trim()) {
    statusMessage.value = 'برای ادامه، یک فایل PDF انتخاب کنید یا متن مقاله را وارد کنید.'
    messageType.value = 'error'
    return
  }

  statusMessage.value = 'ورودی شما آماده است. اجرای تحلیل واقعی پس از اتصال سرویس Backend فعال خواهد شد؛ در حال حاضر هیچ تحلیلی به‌صورت ساختگی تولید نمی‌شود.'
  messageType.value = 'info'
}
</script>

<template>
  <div class="form-page">
    <div class="page-intro">
      <span class="eyebrow"><Sparkles :size="15" /> تحلیل هوشمند</span>
      <h1>تحلیل مقاله جدید</h1>
      <p>مقاله علمی خود را وارد کنید تا برای تحلیل ساختاریافته آماده شود.</p>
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

        <label class="field-label" for="paper-title">عنوان مقاله (اختیاری)</label>
        <input
          id="paper-title"
          v-model="title"
          class="form-input"
          type="text"
          maxlength="250"
          placeholder="عنوان مقاله را وارد کنید..."
        />

        <label class="field-label" for="paper-language">زبان مقاله</label>
        <select id="paper-language" v-model="language" class="form-input">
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
          @text-changed="handleText"
          @file-error="handleFileError"
        />

        <div v-if="statusMessage" class="form-feedback" :class="messageType" role="status" aria-live="polite">
          <AlertCircle v-if="messageType === 'error'" :size="18" />
          <Info v-else :size="18" />
          <span>{{ statusMessage }}</span>
        </div>

        <div class="form-actions">
          <RouterLink to="/" class="secondary-button">
            <ArrowRight :size="17" />
            بازگشت
          </RouterLink>
          <button class="primary-button" type="button" @click="startAnalysis">
            آماده‌سازی تحلیل
            <ArrowLeft :size="18" />
          </button>
        </div>
      </section>

      <aside class="analysis-info-card">
        <div class="info-icon"><FileText :size="23" /></div>
        <h3>چه چیزی دریافت می‌کنید؟</h3>
        <p>سامانه برای تحلیل مقاله، پنج محور زیر را در نظر می‌گیرد:</p>
        <ol>
          <li>مسئله پژوهش (Problem)</li>
          <li>هدف پژوهش (Objective)</li>
          <li>روش‌شناسی (Methodology)</li>
          <li>یافته‌های اصلی (Findings)</li>
          <li>محدودیت‌ها (Limitations)</li>
        </ol>
        <div class="info-note">
          <Sparkles :size="17" />
          <span>در نسخه نهایی، خروجی باید به شواهد موجود در متن مقاله متکی باشد.</span>
        </div>
        <div class="settings-notice">
          <Info :size="17" />
          <span>نسخه فعلی رابط کاربری است؛ پردازش PDF و تحلیل واقعی هنوز به Backend متصل نشده‌اند.</span>
        </div>
      </aside>
    </div>
  </div>
</template>

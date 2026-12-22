<script setup>
import { ref } from 'vue'
import { AlertCircle, FileCheck2, FileText, UploadCloud, X } from 'lucide-vue-next'

const emit = defineEmits(['file-selected', 'text-changed', 'file-error'])
const MAX_FILE_SIZE = 20 * 1024 * 1024
const MAX_TEXT_LENGTH = 200000

const selectedFile = ref(null)
const inputRef = ref(null)
const inputMode = ref('file')
const textContent = ref('')
const errorMessage = ref('')
const isDragging = ref(false)

function resetInputElement() {
  if (inputRef.value) inputRef.value.value = ''
}

function reportError(message) {
  selectedFile.value = null
  errorMessage.value = message
  emit('file-selected', null)
  emit('file-error', message)
}

function handleFile(file) {
  if (!file) return

  const hasPdfExtension = file.name.toLowerCase().endsWith('.pdf')
  const hasPdfMime = !file.type || file.type === 'application/pdf'
  if (!hasPdfExtension || !hasPdfMime) {
    reportError('فقط فایل PDF معتبر قابل انتخاب است. لطفاً فایل دیگری انتخاب کنید.')
    resetInputElement()
    return
  }

  if (file.size === 0) {
    reportError('فایل انتخاب‌شده خالی است. فایل دیگری را امتحان کنید.')
    resetInputElement()
    return
  }

  if (file.size > MAX_FILE_SIZE) {
    reportError('حجم فایل نباید بیشتر از ۲۰ مگابایت باشد.')
    resetInputElement()
    return
  }

  selectedFile.value = file
  errorMessage.value = ''
  emit('file-selected', file)
}

function onFileChange(event) {
  handleFile(event.target.files?.[0])
}

function onDrop(event) {
  isDragging.value = false
  handleFile(event.dataTransfer.files?.[0])
}

function openPicker() {
  // Clearing the native input lets users re-select the same file after a failed attempt.
  resetInputElement()
  inputRef.value?.click()
}

function setMode(mode) {
  if (inputMode.value === mode) return
  inputMode.value = mode
  errorMessage.value = ''
  selectedFile.value = null
  textContent.value = ''
  resetInputElement()
  emit('file-selected', null)
  emit('text-changed', '')
}

function updateText() {
  errorMessage.value = ''
  if (textContent.value.length > MAX_TEXT_LENGTH) {
    textContent.value = textContent.value.slice(0, MAX_TEXT_LENGTH)
    errorMessage.value = 'حداکثر طول متن ۲۰۰ هزار کاراکتر است.'
  }
  emit('text-changed', textContent.value)
}

function removeFile() {
  selectedFile.value = null
  errorMessage.value = ''
  resetInputElement()
  emit('file-selected', null)
}
</script>

<template>
  <div class="na-uploader">
    <div class="na-input-tabs" role="group" aria-label="روش ورود مقاله">
      <button
        type="button"
        :class="{ active: inputMode === 'file' }"
        :aria-pressed="inputMode === 'file'"
        @click="setMode('file')"
      >
        <UploadCloud :size="18" />
        بارگذاری فایل PDF
      </button>
      <button
        type="button"
        :class="{ active: inputMode === 'text' }"
        :aria-pressed="inputMode === 'text'"
        @click="setMode('text')"
      >
        <FileText :size="18" />
        واردکردن متن
      </button>
    </div>

    <div
      v-if="inputMode === 'file'"
      class="na-dropzone"
      :class="{ 'has-file': selectedFile, 'is-dragging': isDragging }"
      @dragenter.prevent="isDragging = true"
      @dragover.prevent="isDragging = true"
      @dragleave.prevent="isDragging = false"
      @drop.prevent="onDrop"
    >
      <input
        ref="inputRef"
        type="file"
        accept=".pdf,application/pdf"
        class="na-visually-hidden"
        aria-label="انتخاب فایل مقاله با فرمت PDF"
        @change="onFileChange"
      />

      <template v-if="!selectedFile">
        <button type="button" class="na-upload-trigger" @click="openPicker">
          <span class="na-upload-symbol"><UploadCloud :size="30" /></span>
          <strong>فایل مقاله را اینجا رها کنید</strong>
          <span>یا برای انتخاب فایل از دستگاه خود کلیک کنید.</span>
          <small>PDF · حداکثر ۲۰ مگابایت</small>
        </button>
      </template>

      <div v-else class="na-selected-file">
        <div class="na-file-type-icon"><FileCheck2 :size="24" /></div>
        <div class="na-file-details">
          <strong :title="selectedFile.name">{{ selectedFile.name }}</strong>
          <span>{{ (selectedFile.size / 1024 / 1024).toFixed(2) }} MB · فایل انتخاب شده</span>
        </div>
        <button type="button" class="na-change-file" @click="openPicker">تغییر فایل</button>
        <button type="button" class="na-remove-file" aria-label="حذف فایل انتخاب‌شده" @click="removeFile">
          <X :size="18" />
        </button>
      </div>
    </div>

    <div v-else class="na-text-entry">
      <label for="na-article-text">متن مقاله یا چکیده</label>
      <textarea
        id="na-article-text"
        v-model="textContent"
        :maxlength="MAX_TEXT_LENGTH"
        placeholder="متن مقاله یا چکیده علمی خود را اینجا وارد کنید..."
        @input="updateText"
      ></textarea>
      <div class="na-text-meta">
        <span>متن تا زمان ارسال در همین صفحه باقی می‌ماند.</span>
        <strong>{{ textContent.length.toLocaleString('fa-IR') }} / {{ MAX_TEXT_LENGTH.toLocaleString('fa-IR') }}</strong>
      </div>
    </div>

    <p v-if="errorMessage" class="na-uploader-error" role="alert">
      <AlertCircle :size="17" />
      {{ errorMessage }}
    </p>
  </div>
</template>

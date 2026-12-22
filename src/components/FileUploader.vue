<script setup>
import { ref } from 'vue'
import { UploadCloud, FileText, X, FileCheck, AlertCircle } from 'lucide-vue-next'

const emit = defineEmits(['file-selected', 'text-changed', 'file-error'])
const selectedFile = ref(null)
const inputRef = ref(null)
const inputMode = ref('file')
const textContent = ref('')
const errorMessage = ref('')
const isDragging = ref(false)

function handleFile(file) {
  if (!file) return

  const isPdf = file.type === 'application/pdf' || file.name.toLowerCase().endsWith('.pdf')
  if (!isPdf) {
    errorMessage.value = 'فقط فایل با فرمت PDF قابل بارگذاری است.'
    emit('file-error', errorMessage.value)
    if (inputRef.value) inputRef.value.value = ''
    return
  }

  if (file.size > 20 * 1024 * 1024) {
    errorMessage.value = 'حجم فایل نباید بیشتر از ۲۰ مگابایت باشد.'
    emit('file-error', errorMessage.value)
    if (inputRef.value) inputRef.value.value = ''
    return
  }

  errorMessage.value = ''
  selectedFile.value = file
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
  if (!selectedFile.value) inputRef.value?.click()
}

function onZoneKeydown(event) {
  if (event.key === 'Enter' || event.key === ' ') {
    event.preventDefault()
    openPicker()
  }
}

function setMode(mode) {
  if (inputMode.value === mode) return
  inputMode.value = mode
  errorMessage.value = ''

  selectedFile.value = null
  textContent.value = ''
  if (inputRef.value) inputRef.value.value = ''
  emit('file-selected', null)
  emit('text-changed', '')
}

function updateText() {
  errorMessage.value = ''
  emit('text-changed', textContent.value)
}

function removeFile() {
  selectedFile.value = null
  errorMessage.value = ''
  if (inputRef.value) inputRef.value.value = ''
  emit('file-selected', null)
}
</script>

<template>
  <div class="uploader-wrapper">
    <div class="upload-tabs" role="group" aria-label="روش ورود مقاله">
      <button
        type="button"
        :class="{ active: inputMode === 'file' }"
        :aria-pressed="inputMode === 'file'"
        @click="setMode('file')"
      >
        <UploadCloud :size="17" />
        بارگذاری PDF
      </button>
      <button
        type="button"
        :class="{ active: inputMode === 'text' }"
        :aria-pressed="inputMode === 'text'"
        @click="setMode('text')"
      >
        <FileText :size="17" />
        ورود متن
      </button>
    </div>

    <div
      v-if="inputMode === 'file'"
      class="upload-zone"
      :class="{ 'has-file': selectedFile, 'is-dragging': isDragging }"
      role="button"
      tabindex="0"
      :aria-label="selectedFile ? 'فایل انتخاب شده؛ برای تغییر فایل کلیک کنید' : 'انتخاب یا رها کردن فایل PDF'"
      @keydown="onZoneKeydown"
      @dragenter.prevent="isDragging = true"
      @dragover.prevent="isDragging = true"
      @dragleave.prevent="isDragging = false"
      @drop.prevent="onDrop"
      @click="openPicker"
    >
      <input
        ref="inputRef"
        type="file"
        accept=".pdf,application/pdf"
        class="visually-hidden"
        aria-label="انتخاب فایل PDF"
        @change="onFileChange"
      />

      <template v-if="!selectedFile">
        <div class="upload-icon"><UploadCloud :size="31" /></div>
        <h3>فایل مقاله خود را اینجا قرار دهید</h3>
        <p>فایل PDF را بکشید و رها کنید یا برای انتخاب کلیک کنید.</p>
        <span class="upload-limit">حداکثر حجم فایل: ۲۰ مگابایت</span>
      </template>

      <div v-else class="selected-file">
        <div class="file-icon"><FileCheck :size="25" /></div>
        <div class="file-info">
          <strong>{{ selectedFile.name }}</strong>
          <span>{{ (selectedFile.size / 1024 / 1024).toFixed(2) }} MB</span>
        </div>
        <button
          type="button"
          class="remove-file"
          aria-label="حذف فایل انتخاب‌شده"
          @click.stop="removeFile"
        >
          <X :size="18" />
        </button>
      </div>
    </div>

    <div v-else class="text-entry">
      <label class="field-label" for="article-text">متن مقاله یا چکیده</label>
      <textarea
        id="article-text"
        v-model="textContent"
        placeholder="متن مقاله یا چکیده علمی خود را اینجا وارد کنید..."
        @input="updateText"
      ></textarea>
      <span>{{ textContent.length.toLocaleString('fa-IR') }} کاراکتر</span>
    </div>

    <p v-if="errorMessage" class="uploader-error" role="alert">
      <AlertCircle :size="16" />
      {{ errorMessage }}
    </p>
  </div>
</template>

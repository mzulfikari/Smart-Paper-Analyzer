
<script setup>
import { ref } from 'vue'
import { UploadCloud, FileText, X, FileCheck } from 'lucide-vue-next'

const emit = defineEmits(['file-selected', 'text-changed'])

const selectedFile = ref(null)
const inputRef = ref(null)
const inputMode = ref('file')
const textContent = ref('')

function handleFile(file) {
  if (!file) return

  if (file.type !== 'application/pdf') {
    alert('لطفاً فقط فایل PDF انتخاب کنید.')
    return
  }

  if (file.size > 20 * 1024 * 1024) {
    alert('حجم فایل نباید بیشتر از ۲۰ مگابایت باشد.')
    return
  }

  selectedFile.value = file
  emit('file-selected', file)
}

function onFileChange(event) {
  handleFile(event.target.files?.[0])
}

function onDrop(event) {
  handleFile(event.dataTransfer.files?.[0])
}

function removeFile() {
  selectedFile.value = null
  if (inputRef.value) inputRef.value.value = ''
  emit('file-selected', null)
}
</script>

<template>
  <div class="uploader-wrapper">
    <div class="upload-tabs">
      <button
        :class="{ active: inputMode === 'file' }"
        @click="inputMode = 'file'"
      >
        <UploadCloud :size="17" />
        بارگذاری PDF
      </button>

      <button
        :class="{ active: inputMode === 'text' }"
        @click="inputMode = 'text'"
      >
        <FileText :size="17" />
        ورود متن
      </button>
    </div>

    <div
      v-if="inputMode === 'file'"
      class="upload-zone"
      @dragover.prevent
      @drop.prevent="onDrop"
      @click="!selectedFile && inputRef?.click()"
      :class="{ 'has-file': selectedFile }"
    >
      <input
        ref="inputRef"
        type="file"
        accept=".pdf,application/pdf"
        hidden
        @change="onFileChange"
      />

      <template v-if="!selectedFile">
        <div class="upload-icon">
          <UploadCloud :size="31" />
        </div>
        <h3>فایل مقاله خود را اینجا قرار دهید</h3>
        <p>فایل PDF را بکشید و رها کنید یا برای انتخاب کلیک کنید.</p>
        <span class="upload-limit">حداکثر حجم فایل: ۲۰ مگابایت</span>
      </template>

      <div v-else class="selected-file">
        <div class="file-icon">
          <FileCheck :size="25" />
        </div>
        <div class="file-info">
          <strong>{{ selectedFile.name }}</strong>
          <span>{{ (selectedFile.size / 1024 / 1024).toFixed(2) }} MB</span>
        </div>
        <button class="remove-file" @click.stop="removeFile">
          <X :size="18" />
        </button>
      </div>
    </div>

    <div v-else class="text-entry">
      <textarea
        v-model="textContent"
        placeholder="متن مقاله یا چکیده علمی خود را اینجا وارد کنید..."
        @input="emit('text-changed', textContent)"
      ></textarea>
      <span>{{ textContent.length }} کاراکتر</span>
    </div>
  </div>
</template>

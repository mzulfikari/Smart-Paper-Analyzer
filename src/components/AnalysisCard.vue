<script setup>
import { computed } from 'vue'
import { AlertCircle, ArrowLeft, FileText, Clock, CheckCircle2, LoaderCircle } from 'lucide-vue-next'

const props = defineProps({
  title: { type: String, default: 'بدون عنوان' },
  description: { type: String, default: '' },
  date: { type: String, default: '' },
  id: { type: [String, Number], required: true },
  status: { type: String, default: 'completed' },
})

const statusLabel = computed(() => {
  if (props.status === 'processing') return 'در حال پردازش'
  if (props.status === 'failed') return 'ناموفق'
  return 'تکمیل‌شده'
})

const statusIcon = computed(() => {
  if (props.status === 'processing') return LoaderCircle
  if (props.status === 'failed') return AlertCircle
  return CheckCircle2
})
</script>

<template>
  <RouterLink :to="`/analysis/${id}`" class="analysis-card" :aria-label="`مشاهده پیش‌نمایش تحلیل ${title}`">
    <div class="analysis-card-icon">
      <FileText :size="21" />
    </div>

    <div class="analysis-card-content">
      <strong>{{ title }}</strong>
      <p>{{ description }}</p>
      <span v-if="date" class="analysis-date">
        <Clock :size="13" />
        {{ date }}
      </span>
    </div>

    <div class="analysis-card-action">
      <span :class="['status-badge', status]">
        <component :is="statusIcon" :size="13" />
        {{ statusLabel }}
      </span>
      <ArrowLeft :size="18" />
    </div>
  </RouterLink>
</template>

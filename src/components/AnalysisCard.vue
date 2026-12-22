
<script setup>
import { ArrowLeft, FileText, Clock } from 'lucide-vue-next'

defineProps({
  title: String,
  description: String,
  date: String,
  id: [String, Number],
  status: {
    type: String,
    default: 'completed'
  }
})
</script>

<template>
  <RouterLink :to="`/analysis/${id}`" class="analysis-card">
    <div class="analysis-card-icon">
      <FileText :size="21" />
    </div>

    <div class="analysis-card-content">
      <strong>{{ title }}</strong>
      <p>{{ description }}</p>
      <span class="analysis-date">
        <Clock :size="13" />
        {{ date }}
      </span>
    </div>

    <div class="analysis-card-action">
      <span :class="['status-badge', status]">
        {{ status === 'completed' ? 'تکمیل شده' : 'در حال پردازش' }}
      </span>
      <ArrowLeft :size="18" />
    </div>
  </RouterLink>
</template>

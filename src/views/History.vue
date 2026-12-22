<script setup>
import { Search, FileText, SlidersHorizontal, X } from 'lucide-vue-next'
import { ref, computed } from 'vue'
import AnalysisCard from '../components/AnalysisCard.vue'

const search = ref('')
const statusFilter = ref('all')

const items = [
  { id: 1, title: 'Artificial Intelligence in Healthcare', description: 'بررسی کاربردهای هوش مصنوعی در حوزه سلامت', date: 'امروز، ۱۰:۳۰', status: 'completed' },
  { id: 2, title: 'Deep Learning for NLP', description: 'مطالعه روش‌های یادگیری عمیق در پردازش زبان', date: 'دیروز، ۱۴:۲۰', status: 'completed' },
  { id: 3, title: 'Machine Learning Research Review', description: 'مروری بر روش‌های یادگیری ماشین', date: 'دیروز، ۰۹:۱۵', status: 'processing' },
]

const filteredItems = computed(() => {
  const query = search.value.trim().toLocaleLowerCase()
  return items.filter((item) => {
    const matchesQuery = !query
      || item.title.toLocaleLowerCase().includes(query)
      || item.description.toLocaleLowerCase().includes(query)
    const matchesStatus = statusFilter.value === 'all' || item.status === statusFilter.value
    return matchesQuery && matchesStatus
  })
})

function clearFilters() {
  search.value = ''
  statusFilter.value = 'all'
}
</script>

<template>
  <div class="history-page">
    <div class="page-intro">
      <span class="eyebrow"><FileText :size="15" /> آرشیو پژوهش</span>
      <h1>تاریخچه تحلیل‌ها</h1>
      <p>جست‌وجو و فیلتر تحلیل‌های قبلی در یک نمای یکپارچه.</p>
    </div>

    <div class="demo-disclaimer" role="note">
      <SlidersHorizontal :size="17" />
      <span>این فهرست داده نمونه است؛ تاریخچه واقعی پس از اتصال Backend نمایش داده می‌شود.</span>
      <span class="demo-label">داده نمونه</span>
    </div>

    <div class="history-toolbar">
      <label class="search-input-wrapper">
        <Search :size="19" aria-hidden="true" />
        <input v-model="search" type="search" aria-label="جست‌وجوی عنوان یا توضیحات مقاله" placeholder="جستجوی عنوان یا توضیحات مقاله..." />
      </label>
      <label class="history-filter">
        <span>وضعیت</span>
        <select v-model="statusFilter" aria-label="فیلتر وضعیت تحلیل">
          <option value="all">همه وضعیت‌ها</option>
          <option value="completed">تکمیل‌شده</option>
          <option value="processing">در حال پردازش</option>
          <option value="failed">ناموفق</option>
        </select>
      </label>
      <span class="history-count">{{ filteredItems.length.toLocaleString('fa-IR') }} تحلیل</span>
      <button v-if="search || statusFilter !== 'all'" class="secondary-button clear-filters" type="button" @click="clearFilters">
        <X :size="15" />
        پاک‌کردن فیلترها
      </button>
    </div>

    <div class="recent-list">
      <AnalysisCard v-for="item in filteredItems" :key="item.id" v-bind="item" />
      <div v-if="!filteredItems.length" class="empty-state">
        <FileText :size="28" />
        <strong>نتیجه‌ای پیدا نشد</strong>
        <p>عبارت جست‌وجو یا فیلتر وضعیت را تغییر دهید.</p>
        <button class="secondary-button" type="button" @click="clearFilters">پاک‌کردن فیلترها</button>
      </div>
    </div>
  </div>
</template>

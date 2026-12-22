
<script setup>
import { Search, FileText } from 'lucide-vue-next'
import { ref, computed } from 'vue'
import AnalysisCard from '../components/AnalysisCard.vue'

const search = ref('')

const items = [
  { id: 1, title: 'Artificial Intelligence in Healthcare', description: 'بررسی کاربردهای هوش مصنوعی در حوزه سلامت', date: 'امروز، ۱۰:۳۰', status: 'completed' },
  { id: 2, title: 'Deep Learning for NLP', description: 'مطالعه روش‌های یادگیری عمیق در پردازش زبان', date: 'دیروز، ۱۴:۲۰', status: 'completed' },
  { id: 3, title: 'Machine Learning Research Review', description: 'مروری بر روش‌های یادگیری ماشین', date: 'دیروز، ۰۹:۱۵', status: 'processing' }
]

const filteredItems = computed(() =>
  items.filter(item => item.title.toLowerCase().includes(search.value.toLowerCase()))
)
</script>

<template>
  <div class="history-page">
    <div class="page-intro">
      <span class="eyebrow"><FileText :size="15" /> آرشیو پژوهش</span>
      <h1>تاریخچه تحلیل‌ها</h1>
      <p>مقالات و تحلیل‌های قبلی خود را مشاهده کنید.</p>
    </div>

    <div class="history-toolbar">
      <div class="search-input-wrapper">
        <Search :size="19" />
        <input v-model="search" placeholder="جستجوی عنوان مقاله..." />
      </div>
      <span>{{ filteredItems.length }} تحلیل</span>
    </div>

    <div class="recent-list">
      <AnalysisCard
        v-for="item in filteredItems"
        :key="item.id"
        v-bind="item"
      />

      <div v-if="!filteredItems.length" class="empty-state">
        مقاله‌ای با این عنوان پیدا نشد.
      </div>
    </div>
  </div>
</template>

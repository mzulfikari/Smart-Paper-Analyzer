<script setup>
import {
  FileText,
  BrainCircuit,
  CheckCircle2,
  Clock,
  Plus,
  ArrowLeft,
  Sparkles,
  Info,
} from 'lucide-vue-next'
import AnalysisCard from '../components/AnalysisCard.vue'

const stats = [
  { label: 'مقالات تحلیل‌شده', value: '۱۲', icon: FileText },
  { label: 'تحلیل‌های موفق', value: '۱۰', icon: CheckCircle2 },
  { label: 'در انتظار تحلیل', value: '۲', icon: Clock },
  { label: 'خلاصه‌های تولیدشده', value: '۵۰', icon: BrainCircuit },
]

const recentAnalyses = [
  {
    id: 1,
    title: 'Artificial Intelligence in Healthcare',
    description: 'بررسی کاربردهای هوش مصنوعی در حوزه سلامت',
    date: 'امروز، ۱۰:۳۰',
    status: 'completed',
  },
  {
    id: 2,
    title: 'Deep Learning for Natural Language Processing',
    description: 'مطالعه روش‌های یادگیری عمیق در پردازش زبان',
    date: 'دیروز، ۱۴:۲۰',
    status: 'completed',
  },
  {
    id: 3,
    title: 'Machine Learning Research Review',
    description: 'مروری بر روش‌های یادگیری ماشین',
    date: 'دیروز، ۰۹:۱۵',
    status: 'processing',
  },
]
</script>

<template>
  <div class="dashboard-page">
    <section class="welcome-banner">
      <div class="welcome-content">
        <span class="welcome-label"><Sparkles :size="15" /> دستیار پژوهشی هوشمند</span>
        <h1>مقالات علمی را هوشمندانه‌تر تحلیل کنید.</h1>
        <p>
          با کمک هوش مصنوعی، ساختار پژوهش، روش‌شناسی و یافته‌های مقالات را در پنج محور بررسی کنید.
        </p>
        <RouterLink to="/analysis/new" class="primary-button">
          <Plus :size="19" />
          تحلیل مقاله جدید
        </RouterLink>
      </div>

      <div class="welcome-decoration" aria-hidden="true">
        <div class="decoration-circle circle-one"></div>
        <div class="decoration-circle circle-two"></div>
        <div class="decoration-icon"><BrainCircuit :size="65" /></div>
      </div>
    </section>

    <section class="demo-disclaimer" role="note">
      <Info :size="17" />
      <span>اطلاعات این داشبورد و تحلیل‌های اخیر، داده‌های نمونه نمایشی هستند و از حساب یا دیتابیس واقعی دریافت نشده‌اند.</span>
      <span class="demo-label">داده نمونه</span>
    </section>

    <section class="stats-grid" aria-label="آمار نمونه">
      <div v-for="stat in stats" :key="stat.label" class="stat-card">
        <div class="stat-icon"><component :is="stat.icon" :size="22" /></div>
        <div>
          <span>{{ stat.label }}</span>
          <strong>{{ stat.value }}</strong>
        </div>
      </div>
    </section>

    <section class="section-block">
      <div class="section-heading">
        <div>
          <h2>آخرین تحلیل‌ها</h2>
          <p>نمونه‌ای از نحوه نمایش تحلیل‌های ثبت‌شده.</p>
        </div>
        <RouterLink to="/history" class="text-link">
          مشاهده همه
          <ArrowLeft :size="16" />
        </RouterLink>
      </div>

      <div class="recent-list">
        <AnalysisCard v-for="analysis in recentAnalyses" :key="analysis.id" v-bind="analysis" />
      </div>
    </section>
  </div>
</template>

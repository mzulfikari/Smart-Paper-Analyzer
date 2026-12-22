<script setup>
import {
  ArrowLeft,
  ArrowUpLeft,
  BookOpen,
  BrainCircuit,
  CheckCircle2,
  Clock3,
  FileSearch,
  FileText,
  Info,
  Plus,
  ShieldCheck,
  Sparkles,
  UploadCloud,
} from 'lucide-vue-next'
import AnalysisCard from '../components/AnalysisCard.vue'

const stats = [
  { label: 'مقالات تحلیل‌شده', value: '۱۲', detail: 'نمونه نمایشی', icon: FileText, tone: 'blue' },
  { label: 'تحلیل‌های موفق', value: '۱۰', detail: 'نمونه نمایشی', icon: CheckCircle2, tone: 'green' },
  { label: 'در انتظار تحلیل', value: '۲', detail: 'نمونه نمایشی', icon: Clock3, tone: 'amber' },
  { label: 'خلاصه‌های تولیدشده', value: '۵۰', detail: 'نمونه نمایشی', icon: BrainCircuit, tone: 'violet' },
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

const workflow = [
  { number: '۰۱', title: 'مقاله را وارد کنید', description: 'فایل PDF یا متن مقاله را انتخاب کنید.', icon: UploadCloud },
  { number: '۰۲', title: 'تحلیل ساختاریافته', description: 'پژوهش در پنج محور مشخص بررسی می‌شود.', icon: FileSearch },
  { number: '۰۳', title: 'گزارش را مرور کنید', description: 'یافته‌ها و شواهد را در یک گزارش ببینید.', icon: BookOpen },
]
</script>

<template>
  <div class="dashboard-page dashboard-v2">
    <section class="dashboard-hero">
      <div class="dashboard-hero-content">
        <span class="dashboard-kicker"><Sparkles :size="15" /> فضای پژوهش هوشمند</span>
        <h1>از مقاله تا درک عمیق‌تر پژوهش</h1>
        <p>مقاله علمی خود را وارد کنید و مسئله، هدف، روش‌شناسی، یافته‌ها و محدودیت‌های آن را در یک گزارش منسجم مرور کنید.</p>
        <div class="dashboard-hero-actions">
          <RouterLink to="/analysis/new" class="primary-button dashboard-primary-cta">
            <Plus :size="19" />
            شروع تحلیل مقاله
            <ArrowLeft :size="17" />
          </RouterLink>
          <RouterLink to="/history" class="dashboard-secondary-cta">
            مشاهده تاریخچه
            <ArrowUpLeft :size="16" />
          </RouterLink>
        </div>
        <div class="dashboard-trust-line">
          <ShieldCheck :size="16" />
          <span>تمرکز بر شواهد متن مقاله و تفکیک اطلاعات نامشخص</span>
        </div>
      </div>
      <div class="dashboard-hero-art" aria-hidden="true">
        <div class="hero-orbit hero-orbit-outer"></div>
        <div class="hero-orbit hero-orbit-inner"></div>
        <div class="hero-document">
          <div class="hero-document-top"><span></span><span></span><span></span></div>
          <div class="hero-document-mark"><BrainCircuit :size="39" /></div>
          <i></i><i></i><i></i>
          <div class="hero-document-tag">AI RESEARCH</div>
        </div>
        <div class="hero-floating hero-floating-top"><FileText :size="18" /></div>
        <div class="hero-floating hero-floating-bottom"><CheckCircle2 :size="18" /></div>
      </div>
    </section>

    <section class="demo-disclaimer dashboard-demo-note" role="note">
      <Info :size="17" />
      <span>آمار و فهرست زیر داده‌های نمونه برای نمایش رابط کاربری هستند؛ هنوز از حساب کاربری یا پایگاه داده دریافت نمی‌شوند.</span>
      <span class="demo-label">داده نمونه</span>
    </section>

    <section class="dashboard-stats-section" aria-label="آمار نمونه">
      <div class="dashboard-section-heading">
        <div>
          <span class="dashboard-section-eyebrow">OVERVIEW</span>
          <h2>نمای کلی فعالیت</h2>
          <p>مروری سریع بر وضعیت نمونه فعالیت‌های پژوهشی</p>
        </div>
      </div>
      <div class="dashboard-stats-grid">
        <article v-for="stat in stats" :key="stat.label" class="dashboard-stat-card">
          <div class="dashboard-stat-top">
            <span class="dashboard-stat-icon" :class="'tone-' + stat.tone"><component :is="stat.icon" :size="21" /></span>
            <span class="dashboard-stat-caption">{{ stat.detail }}</span>
          </div>
          <strong class="dashboard-stat-value">{{ stat.value }}</strong>
          <span class="dashboard-stat-label">{{ stat.label }}</span>
        </article>
      </div>
    </section>

    <section class="dashboard-workflow-section">
      <div class="dashboard-section-heading">
        <div>
          <span class="dashboard-section-eyebrow">HOW IT WORKS</span>
          <h2>مسیر تحلیل مقاله</h2>
          <p>سه گام ساده از ورود مقاله تا مرور گزارش</p>
        </div>
        <RouterLink to="/analysis/new" class="text-link">شروع کنید <ArrowLeft :size="16" /></RouterLink>
      </div>
      <div class="dashboard-workflow-grid">
        <article v-for="step in workflow" :key="step.number" class="dashboard-workflow-card">
          <div class="dashboard-workflow-top">
            <span class="dashboard-workflow-icon"><component :is="step.icon" :size="21" /></span>
            <span class="dashboard-step-number">{{ step.number }}</span>
          </div>
          <h3>{{ step.title }}</h3>
          <p>{{ step.description }}</p>
        </article>
      </div>
    </section>

    <section class="dashboard-recent-section">
      <div class="dashboard-section-heading">
        <div>
          <span class="dashboard-section-eyebrow">RECENT ACTIVITY</span>
          <h2>آخرین تحلیل‌ها</h2>
          <p>برای مشاهده پیش‌نمایش هر گزارش، آن را انتخاب کنید.</p>
        </div>
        <RouterLink to="/history" class="text-link">همه تحلیل‌ها <ArrowLeft :size="16" /></RouterLink>
      </div>
      <div class="recent-list">
        <AnalysisCard v-for="analysis in recentAnalyses" :key="analysis.id" v-bind="analysis" />
      </div>
    </section>
  </div>
</template>

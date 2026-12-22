<script setup>
import { ref } from 'vue'
import { useRoute } from 'vue-router'
import { FileText, ChevronLeft, Quote, Info } from 'lucide-vue-next'
import { useTheme } from '../composables/useTheme'

const route = useRoute()
const activeSection = ref(0)
const { preferences } = useTheme()

const sections = [
  {
    title: 'مسئله پژوهش',
    english: 'Research Problem',
    content: 'این متن صرفاً نمونه‌ای نمایشی برای نشان دادن نحوه ارائه مسئله پژوهش است و از یک مقاله واقعی استخراج نشده است.',
    evidence: 'Sample evidence text — replace with a verified quotation from the source paper.',
    page: 2,
  },
  {
    title: 'اهداف پژوهش',
    english: 'Research Objectives',
    content: 'این متن نمونه، هدف پژوهش را در قالبی کوتاه نمایش می‌دهد. محتوای واقعی باید از متن مقاله استخراج و مستند شود.',
    evidence: 'Sample objective evidence — replace with a verified quotation from the source paper.',
    page: 3,
  },
  {
    title: 'روش‌شناسی',
    english: 'Methodology',
    content: 'در این قسمت نوع مطالعه، داده‌ها و روش اجرا نمایش داده می‌شوند؛ در این نسخه اطلاعات صرفاً آزمایشی هستند.',
    evidence: 'Sample methodology evidence — replace with a verified quotation from the source paper.',
    page: 4,
  },
  {
    title: 'یافته‌های اصلی',
    english: 'Main Findings',
    content: 'این بخش برای نمایش یافته‌های اصلی طراحی شده است. هیچ نتیجه پژوهشی واقعی در این نمونه ادعا نمی‌شود.',
    evidence: 'Sample findings evidence — replace with a verified quotation from the source paper.',
    page: 8,
  },
  {
    title: 'محدودیت‌ها',
    english: 'Limitations',
    content: 'در نسخه نهایی، محدودیت‌های اعلام‌شده توسط نویسنده باید از برداشت تحلیلی مدل جدا نمایش داده شوند.',
    evidence: 'Sample limitations evidence — replace with a verified quotation from the source paper.',
    page: 11,
  },
]

function goToSection(index) {
  activeSection.value = Math.min(Math.max(index, 0), sections.length - 1)
}
</script>

<template>
  <div class="result-page">
    <div class="page-intro result-intro">
      <span class="eyebrow"><FileText :size="15" /> گزارش تحلیل</span>
      <h1>نتیجه تحلیل مقاله</h1>
      <p>شناسه تحلیل: #{{ route.params.id }}</p>
    </div>

    <div class="demo-disclaimer" role="note">
      <Info :size="17" />
      <span>این صفحه فقط پیش‌نمایش رابط نتیجه است. متن‌ها، شواهد و شماره صفحات نمونه‌اند و نباید به‌عنوان تحلیل واقعی استناد شوند.</span>
      <span class="demo-label">پیش‌نمایش</span>
    </div>

    <div class="result-summary">
      <div class="result-file-icon"><FileText :size="26" /></div>
      <div>
        <strong>نمونه مقاله پژوهشی</strong>
        <p>پیش‌نمایش ساختار گزارش · پنج محور تحلیل</p>
      </div>
      <span class="status-badge completed">پیش‌نمایش</span>
    </div>

    <div class="result-layout">
      <aside class="result-navigation" aria-label="بخش‌های گزارش">
        <h3>بخش‌های تحلیل</h3>
        <button
          v-for="(section, index) in sections"
          :key="section.english"
          type="button"
          :class="{ active: activeSection === index }"
          :aria-current="activeSection === index ? 'step' : undefined"
          @click="goToSection(index)"
        >
          <span>{{ index + 1 }}</span>
          {{ section.title }}
        </button>
      </aside>

      <section class="result-content" aria-live="polite">
        <article class="result-section">
          <div class="result-section-heading">
            <div>
              <span>بخش {{ (activeSection + 1).toLocaleString('fa-IR') }} از ۵</span>
              <h2>{{ sections[activeSection].title }}</h2>
              <p>{{ sections[activeSection].english }}</p>
            </div>
          </div>

          <div class="result-text">
            <h3>خلاصه تحلیل</h3>
            <p>{{ sections[activeSection].content }}</p>
          </div>

          <div v-if="preferences.showEvidence" class="evidence-box">
            <div class="evidence-heading">
              <Quote :size="19" />
              <strong>شواهد از متن مقاله</strong>
            </div>
            <blockquote>{{ sections[activeSection].evidence }}</blockquote>
            <span v-if="preferences.showPageNumbers" class="page-reference">
              صفحه {{ sections[activeSection].page.toLocaleString('fa-IR') }} — نمونه
            </span>
          </div>

          <div class="result-navigation-actions">
            <button
              class="secondary-button"
              type="button"
              :disabled="activeSection === 0"
              @click="goToSection(activeSection - 1)"
            >
              بخش قبلی
            </button>
            <button
              class="primary-button"
              type="button"
              :disabled="activeSection === sections.length - 1"
              @click="goToSection(activeSection + 1)"
            >
              بخش بعدی
              <ChevronLeft :size="17" />
            </button>
          </div>
        </article>
      </section>
    </div>
  </div>
</template>

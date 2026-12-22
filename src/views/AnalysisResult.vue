
<script setup>
import { ref } from 'vue'
import { useRoute } from 'vue-router'
import { FileText, Download, ChevronDown, Quote } from 'lucide-vue-next'

const route = useRoute()
const activeSection = ref(0)

const sections = [
  {
    title: 'مسئله پژوهش',
    english: 'Research Problem',
    content: 'این پژوهش به بررسی چالش‌ها و مسائل اصلی در استفاده از هوش مصنوعی در حوزه سلامت می‌پردازد.',
    evidence: 'Artificial intelligence has emerged as a promising technology in healthcare...',
    page: 2
  },
  {
    title: 'اهداف پژوهش',
    english: 'Research Objectives',
    content: 'هدف اصلی مقاله بررسی تأثیر فناوری‌های هوش مصنوعی بر بهبود کیفیت خدمات پزشکی است.',
    evidence: 'This study aims to investigate the impact of AI technologies...',
    page: 3
  },
  {
    title: 'روش‌شناسی',
    english: 'Methodology',
    content: 'مطالعه از روش مرور نظام‌مند منابع علمی برای بررسی پژوهش‌های پیشین استفاده کرده است.',
    evidence: 'A systematic review methodology was adopted...',
    page: 4
  },
  {
    title: 'یافته‌های اصلی',
    english: 'Main Findings',
    content: 'نتایج نشان می‌دهد هوش مصنوعی می‌تواند در تشخیص و پیش‌بینی بیماری‌ها نقش مؤثری داشته باشد.',
    evidence: 'The findings indicate significant improvements in diagnostic accuracy...',
    page: 8
  },
  {
    title: 'محدودیت‌ها',
    english: 'Limitations',
    content: 'محدودیت‌های این مطالعه شامل محدودیت داده‌ها و تفاوت در روش‌های ارزیابی پژوهش‌های بررسی‌شده است.',
    evidence: 'The study is limited by the availability of consistent datasets...',
    page: 11
  }
]
</script>

<template>
  <div class="result-page">
    <div class="page-intro result-intro">
      <span class="eyebrow"><FileText :size="15" /> گزارش تحلیل</span>
      <h1>نتیجه تحلیل مقاله</h1>
      <p>شناسه تحلیل: #{{ route.params.id }}</p>
    </div>

    <div class="result-summary">
      <div class="result-file-icon"><FileText :size="26" /></div>
      <div>
        <strong>Artificial Intelligence in Healthcare</strong>
        <p>مقاله علمی · زبان انگلیسی · ۱۲ صفحه</p>
      </div>
      <span class="status-badge completed">تحلیل تکمیل شده</span>
    </div>

    <div class="result-layout">
      <aside class="result-navigation">
        <h3>بخش‌های تحلیل</h3>

        <button
          v-for="(section, index) in sections"
          :key="section.english"
          :class="{ active: activeSection === index }"
          @click="activeSection = index"
        >
          <span>{{ index + 1 }}</span>
          {{ section.title }}
        </button>
      </aside>

      <section class="result-content">
        <template v-for="(section, index) in sections" :key="section.english">
          <article v-if="activeSection === index" class="result-section">
            <div class="result-section-heading">
              <div>
                <span>بخش {{ index + 1 }} از ۵</span>
                <h2>{{ section.title }}</h2>
                <p>{{ section.english }}</p>
              </div>

              <button class="icon-button" aria-label="دانلود">
                <Download :size="19" />
              </button>
            </div>

            <div class="result-text">
              <h3>خلاصه تحلیل</h3>
              <p>{{ section.content }}</p>
            </div>

            <div class="evidence-box">
              <div class="evidence-heading">
                <Quote :size="19" />
                <strong>شواهد از متن مقاله</strong>
              </div>

              <blockquote>{{ section.evidence }}</blockquote>
              <span class="page-reference">صفحه {{ section.page }}</span>
            </div>

            <div class="result-navigation-actions">
              <button
                class="secondary-button"
                :disabled="activeSection === 0"
                @click="activeSection--"
              >
                بخش قبلی
              </button>

              <button
                class="primary-button"
                :disabled="activeSection === 4"
                @click="activeSection++"
              >
                بخش بعدی
                <ChevronDown :size="17" />
              </button>
            </div>
          </article>
        </template>
      </section>
    </div>
  </div>
</template>
                                                                                                                
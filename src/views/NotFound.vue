<script setup>
import { ArrowRight, SearchX } from 'lucide-vue-next'
</script>

<template>
  <section class="not-found-page">
    <div class="not-found-icon"><SearchX :size="34" /></div>
    <span class="eyebrow">خطای ۴۰۴</span>
    <h1>این صفحه پیدا نشد</h1>
    <p>نشانی واردشده معتبر نیست یا صفحه موردنظر در دسترس نیست.</p>
    <RouterLink to="/" class="primary-button">
      <ArrowRight :size="17" />
      بازگشت به داشبورد
    </RouterLink>
  </section>
</template>

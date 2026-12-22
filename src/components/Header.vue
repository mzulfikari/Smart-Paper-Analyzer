<script setup>
import { Bell, Menu, Sun, Moon } from 'lucide-vue-next'
import { useTheme } from '../composables/useTheme'

defineProps({ title: String })
defineEmits(['toggle-sidebar'])
const { isDark, update } = useTheme()
</script>

<template>
  <header class="top-header">
    <div class="header-right">
      <button class="icon-button mobile-menu" aria-label="باز کردن منو" @click="$emit('toggle-sidebar')"><Menu :size="22" /></button>
      <div class="breadcrumb"><span>فضای پژوهشی</span><span class="breadcrumb-separator">/</span><strong>{{ title }}</strong></div>
    </div>
    <div class="header-left">
      <button class="icon-button theme-toggle" :aria-label="isDark ? 'فعال‌سازی حالت روشن' : 'فعال‌سازی حالت تاریک'" @click="update('theme', isDark ? 'light' : 'dark')">
        <Sun v-if="isDark" :size="19" /><Moon v-else :size="19" />
      </button>
      <button class="icon-button notification-button" aria-label="اعلان‌ها"><Bell :size="19" /></button>
      <div class="header-divider"></div>
      <div class="user-profile"><div class="avatar">SP</div><div class="user-info"><strong>پژوهشگر</strong><span>حساب کاربری</span></div></div>
    </div>
  </header>
</template>

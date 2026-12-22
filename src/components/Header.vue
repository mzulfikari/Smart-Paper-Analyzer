<script setup>
import { Menu, Sun, Moon } from 'lucide-vue-next'
import { useTheme } from '../composables/useTheme'

defineProps({ title: String, sidebarOpen: { type: Boolean, default: false } })
defineEmits(['toggle-sidebar'])
const { isDark, update } = useTheme()
</script>

<template>
  <header class="top-header">
    <div class="header-right">
      <button class="icon-button mobile-menu" type="button" aria-label="باز کردن منو" aria-controls="app-sidebar" :aria-expanded="sidebarOpen" @click="$emit('toggle-sidebar')">
        <Menu :size="22" />
      </button>
      <div class="breadcrumb" aria-label="مسیر صفحه">
        <span>فضای پژوهشی</span>
        <span class="breadcrumb-separator" aria-hidden="true">/</span>
        <strong>{{ title }}</strong>
      </div>
    </div>
    <div class="header-left">
      <button
        class="icon-button theme-toggle"
        type="button"
        :aria-label="isDark ? 'فعال‌سازی حالت روشن' : 'فعال‌سازی حالت تاریک'"
        :title="isDark ? 'حالت روشن' : 'حالت تاریک'"
        @click="update('theme', isDark ? 'light' : 'dark')"
      >
        <Sun v-if="isDark" :size="19" />
        <Moon v-else :size="19" />
      </button>
      <div class="header-divider"></div>
      <div class="user-profile" aria-label="حساب کاربری آزمایشی">
        <div class="avatar">SP</div>
        <div class="user-info"><strong>پژوهشگر</strong><span>حساب کاربری آزمایشی</span></div>
      </div>
    </div>
  </header>
</template>

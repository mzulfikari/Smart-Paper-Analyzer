<script setup>
import { useRoute } from 'vue-router'
import { LayoutDashboard, FilePlus2, Files, Settings, BookOpen, X, Sparkles } from 'lucide-vue-next'

defineProps({ open: Boolean })
defineEmits(['close'])
const route = useRoute()

const menuItems = [
  { title: 'داشبورد', path: '/', icon: LayoutDashboard },
  { title: 'تحلیل مقاله جدید', path: '/analysis/new', icon: FilePlus2 },
  { title: 'تاریخچه تحلیل‌ها', path: '/history', icon: Files },
]

function isActive(path) {
  return path === '/' ? route.path === '/' : route.path === path
}
</script>

<template>
  <aside id="app-sidebar" class="sidebar" :class="{ 'sidebar-open': open }" aria-label="منوی اصلی">
    <div class="sidebar-top">
      <RouterLink to="/" class="brand" @click="$emit('close')">
        <div class="brand-icon"><BookOpen :size="23" /></div>
        <div><strong>Smart Paper</strong><span>AI RESEARCH ASSISTANT</span></div>
      </RouterLink>
      <button class="mobile-close icon-button" type="button" aria-label="بستن منو" @click="$emit('close')">
        <X :size="20" />
      </button>
    </div>

    <div class="sidebar-label">فضای کاری</div>
    <nav class="sidebar-nav">
      <RouterLink
        v-for="item in menuItems"
        :key="item.path"
        :to="item.path"
        class="nav-item"
        :class="{ active: isActive(item.path) }"
        :aria-current="isActive(item.path) ? 'page' : undefined"
        @click="$emit('close')"
      >
        <component :is="item.icon" :size="19" />
        <span>{{ item.title }}</span>
      </RouterLink>
    </nav>

    <div class="sidebar-spacer"></div>
    <div class="sidebar-promo">
      <div class="promo-icon"><Sparkles :size="20" /></div>
      <strong>ایده‌ات را به پژوهش تبدیل کن</strong>
      <p>مقاله علمی را در پنج محور ساختاریافته بررسی کن.</p>
      <RouterLink to="/analysis/new" @click="$emit('close')">شروع تحلیل جدید</RouterLink>
    </div>
    <RouterLink
      to="/settings"
      class="nav-item settings-link"
      :class="{ active: route.path.startsWith('/settings') }"
      :aria-current="route.path.startsWith('/settings') ? 'page' : undefined"
      @click="$emit('close')"
    >
      <Settings :size="19" />
      <span>تنظیمات</span>
    </RouterLink>
    <div class="sidebar-bottom"><span class="status-dot"></span> نسخه آزمایشی پروژه</div>
  </aside>
</template>

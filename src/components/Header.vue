<script setup>
import { computed } from "vue";
import { useRouter } from "vue-router";
import { Menu, Sun, Moon, LogOut } from "lucide-vue-next";
import { useTheme } from "../composables/useTheme";
import { authState, signOut } from "../services/auth";

defineProps({ title: String, sidebarOpen: { type: Boolean, default: false } });
defineEmits(["toggle-sidebar"]);
const { isDark, update } = useTheme();
const router = useRouter();
const displayName = computed(() => {
  const user = authState.user;
  return [user?.first_name, user?.last_name].filter(Boolean).join(" ") || user?.username || "پژوهشگر";
});

async function logout() {
  await signOut();
  await router.replace({ name: "login" });
}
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
      <button class="icon-button theme-toggle" type="button" :aria-label="isDark ? 'فعال‌سازی حالت روشن' : 'فعال‌سازی حالت تاریک'" :title="isDark ? 'حالت روشن' : 'حالت تاریک'" @click="update('theme', isDark ? 'light' : 'dark')">
        <Sun v-if="isDark" :size="19" /><Moon v-else :size="19" />
      </button>
      <div class="header-divider"></div>
      <div class="user-profile" aria-label="حساب کاربری">
        <div class="avatar">{{ displayName.slice(0, 1) }}</div>
        <div class="user-info"><strong>{{ displayName }}</strong><span>{{ authState.user?.email }}</span></div>
      </div>
      <button class="icon-button" type="button" aria-label="خروج از حساب" title="خروج از حساب" @click="logout"><LogOut :size="18" /></button>
    </div>
  </header>
</template>

<script setup>
import { computed, onMounted, onUnmounted, ref, watch } from "vue";
import { useRoute } from "vue-router";
import Sidebar from "./components/Sidebar.vue";
import Header from "./components/Header.vue";

const route = useRoute();
const sidebarOpen = ref(false);
const isPublicPage = computed(() => Boolean(route.meta.public));
const pageTitle = computed(() => route.meta.title || "Smart Paper Analyzer");

watch(() => route.fullPath, () => { sidebarOpen.value = false; });

function handleGlobalKeydown(event) {
  if (event.key === "Escape" && sidebarOpen.value) sidebarOpen.value = false;
}

onMounted(() => window.addEventListener("keydown", handleGlobalKeydown));
onUnmounted(() => window.removeEventListener("keydown", handleGlobalKeydown));
</script>

<template>
  <RouterView v-if="isPublicPage" />
  <div v-else class="app-shell">
    <Sidebar :open="sidebarOpen" @close="sidebarOpen = false" />
    <button v-if="sidebarOpen" class="sidebar-overlay" aria-label="بستن منو" @click="sidebarOpen = false"></button>
    <main class="main-content">
      <Header :title="pageTitle" :sidebar-open="sidebarOpen" @toggle-sidebar="sidebarOpen = !sidebarOpen" />
      <div class="page-container"><RouterView /></div>
      <footer class="app-footer">
        <span>Smart Paper Analyzer</span>
        <span>دستیار هوشمند تحلیل مقالات علمی</span>
      </footer>
    </main>
  </div>
</template>

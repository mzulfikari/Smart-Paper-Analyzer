<script setup>
import { Search, FileText, SlidersHorizontal, X } from "lucide-vue-next";
import { ref, computed, onMounted } from "vue";
import AnalysisCard from "../components/AnalysisCard.vue";
import api, { getApiErrorMessage } from "../services/api";

const search = ref("");
const statusFilter = ref("all");
const items = ref([]);
const loading = ref(true);
const error = ref("");

const filteredItems = computed(() => {
  const query = search.value.trim().toLocaleLowerCase();
  return items.value.filter((item) => {
    const matchesQuery = !query || item.title.toLocaleLowerCase().includes(query)
      || item.description.toLocaleLowerCase().includes(query);
    const matchesStatus = statusFilter.value === "all" || item.status === statusFilter.value;
    return matchesQuery && matchesStatus;
  });
});

function clearFilters() {
  search.value = "";
  statusFilter.value = "all";
}

function formatDate(value) {
  if (!value) return "";
  return new Intl.DateTimeFormat("fa-IR", { dateStyle: "medium", timeStyle: "short" }).format(new Date(value));
}

function statusText(status) {
  return ({ pending: "در انتظار شروع", processing: "در حال پردازش", completed: "تحلیل تکمیل شد", failed: "تحلیل ناموفق" })[status] || "وضعیت نامشخص";
}

async function loadHistory() {
  loading.value = true;
  error.value = "";
  try {
    const [analysesResponse, papersResponse] = await Promise.all([
      api.get("/analyses/"),
      api.get("/papers/"),
    ]);
    const papers = papersResponse.data.results || [];
    const titles = new Map(papers.map((paper) => [paper.id, paper.title]));
    items.value = (analysesResponse.data.results || []).map((analysis) => ({
      id: analysis.id,
      title: titles.get(analysis.paper_id) || "مقاله پژوهشی",
      description: statusText(analysis.status),
      date: formatDate(analysis.created_at),
      status: analysis.status,
    }));
  } catch (exception) {
    error.value = getApiErrorMessage(exception);
  } finally {
    loading.value = false;
  }
}

onMounted(loadHistory);
</script>

<template>
  <div class="history-page">
    <div class="page-intro">
      <span class="eyebrow"><FileText :size="15" /> آرشیو پژوهش</span>
      <h1>تاریخچه تحلیل‌ها</h1>
      <p>جست‌وجو و فیلتر درخواست‌های تحلیل ثبت‌شده در حساب شما.</p>
    </div>

    <p v-if="error" class="dashboard-load-error" role="alert">{{ error }}</p>

    <div class="history-toolbar">
      <label class="search-input-wrapper"><Search :size="19" aria-hidden="true" /><input v-model="search" type="search" aria-label="جست‌وجوی عنوان یا توضیحات مقاله" placeholder="جستجوی عنوان یا توضیحات مقاله..." /></label>
      <label class="history-filter"><span>وضعیت</span><select v-model="statusFilter" aria-label="فیلتر وضعیت تحلیل">
        <option value="all">همه وضعیت‌ها</option><option value="completed">تکمیل‌شده</option><option value="processing">در حال پردازش</option><option value="pending">در انتظار</option><option value="failed">ناموفق</option>
      </select></label>
      <span class="history-count">{{ filteredItems.length.toLocaleString("fa-IR") }} تحلیل</span>
      <button v-if="search || statusFilter !== 'all'" class="secondary-button clear-filters" type="button" @click="clearFilters"><X :size="15" /> پاک‌کردن فیلترها</button>
    </div>

    <div v-if="loading" class="dashboard-empty-state">در حال دریافت تاریخچه...</div>
    <div v-else-if="!filteredItems.length" class="empty-state">
      <SlidersHorizontal :size="28" /><strong>{{ items.length ? "نتیجه‌ای پیدا نشد" : "هنوز تحلیلی ثبت نشده است" }}</strong>
      <p>{{ items.length ? "عبارت جست‌وجو یا فیلتر وضعیت را تغییر دهید." : "پس از ثبت درخواست تحلیل، سوابق شما اینجا نمایش داده می‌شوند." }}</p>
      <button v-if="items.length && (search || statusFilter !== 'all')" class="secondary-button" type="button" @click="clearFilters">پاک‌کردن فیلترها</button>
      <RouterLink v-else to="/analysis/new" class="primary-button">شروع تحلیل مقاله</RouterLink>
    </div>
    <div v-else class="recent-list"><AnalysisCard v-for="item in filteredItems" :key="item.id" v-bind="item" /></div>
  </div>
</template>

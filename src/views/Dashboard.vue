<script setup>
import { computed, onMounted, ref } from "vue";
import {
  ArrowLeft, ArrowUpLeft, BookOpen, BrainCircuit, CheckCircle2, Clock3,
  FileSearch, FileText, Plus, ShieldCheck, Sparkles, UploadCloud,
} from "lucide-vue-next";
import AnalysisCard from "../components/AnalysisCard.vue";
import api, { getApiErrorMessage } from "../services/api";
import "../assets/styles/workspace.css";
import { fetchAllPages } from "../services/pagination";

const papersCount = ref(0);
const analysesCount = ref(0);
const completedCount = ref(0);
const processingCount = ref(0);
const recentAnalyses = ref([]);
const loading = ref(true);
const loadError = ref("");

const stats = computed(() => [
  { label: "مقالات ثبت‌شده", value: papersCount.value, detail: "در حساب شما", icon: FileText, tone: "blue" },
  { label: "تحلیل‌های ثبت‌شده", value: analysesCount.value, detail: "درخواست‌های تحلیل", icon: BrainCircuit, tone: "violet" },
  { label: "تحلیل‌های تکمیل‌شده", value: completedCount.value, detail: "گزارش آماده", icon: CheckCircle2, tone: "green" },
  { label: "در حال پردازش", value: processingCount.value, detail: "در انتظار تکمیل", icon: Clock3, tone: "amber" },
]);

const workflow = [
  { number: "۰۱", english: "UPLOAD", title: "مقاله را وارد کنید", description: "فایل PDF یا متن مقاله را انتخاب کنید.", icon: UploadCloud },
  { number: "۰۲", english: "ANALYZE", title: "تحلیل ساختاریافته", description: "محتوای پژوهش در پنج محور بررسی می‌شود.", icon: FileSearch },
  { number: "۰۳", english: "REVIEW", title: "گزارش را مرور کنید", description: "نتایج و شواهد را در یک گزارش ببینید.", icon: BookOpen },
];

function formatDate(value) {
  if (!value) return "";
  return new Intl.DateTimeFormat("fa-IR", { dateStyle: "medium", timeStyle: "short" }).format(new Date(value));
}

function statusText(status) {
  return ({ pending: "در انتظار شروع", processing: "در حال پردازش", completed: "تحلیل تکمیل شد", failed: "تحلیل ناموفق" })[status] || "وضعیت نامشخص";
}

async function loadDashboard() {
  loading.value = true;
  loadError.value = "";
  try {
    const [papers, analyses] = await Promise.all([
      fetchAllPages("/papers/"),
      fetchAllPages("/analyses/"),
    ]);
    const paperTitles = new Map(papers.map((paper) => [paper.id, paper.title]));
    papersCount.value = papers.length;
    analysesCount.value = analyses.length;
    completedCount.value = analyses.filter((item) => item.status === "completed").length;
    processingCount.value = analyses.filter((item) => ["pending", "processing"].includes(item.status)).length;
    recentAnalyses.value = analyses.slice(0, 5).map((item) => ({
      id: item.id,
      title: item.paper_title || paperTitles.get(item.paper_id) || "مقاله پژوهشی",
      description: statusText(item.status),
      date: formatDate(item.created_at),
      status: item.status,
    }));
  } catch (error) {
    loadError.value = getApiErrorMessage(error);
  } finally {
    loading.value = false;
  }
}

onMounted(loadDashboard);
</script>

<template>
  <div class="dashboard-page dashboard-v2">
    <section class="dashboard-hero">
      <div class="dashboard-hero-content">
        <span class="dashboard-kicker"><Sparkles :size="15" /> فضای پژوهش هوشمند</span>
        <h1>از مقاله تا درک عمیق‌تر پژوهش</h1>
        <p>مقاله علمی خود را وارد کنید و مسئله، هدف، روش‌شناسی، یافته‌ها و محدودیت‌های آن را در یک گزارش منسجم مرور کنید.</p>
        <div class="dashboard-hero-actions">
          <RouterLink to="/analysis/new" class="primary-button dashboard-primary-cta"><Plus :size="19" /> شروع تحلیل مقاله <ArrowLeft :size="17" /></RouterLink>
          <RouterLink to="/history" class="dashboard-secondary-cta">مشاهده تاریخچه <ArrowUpLeft :size="16" /></RouterLink>
        </div>
        <div class="dashboard-trust-line"><ShieldCheck :size="16" /><span>تمرکز بر شواهد متن مقاله و تفکیک اطلاعات نامشخص</span></div>
      </div>
      <div class="dashboard-hero-art" aria-hidden="true">
        <div class="hero-orbit hero-orbit-outer"></div><div class="hero-orbit hero-orbit-inner"></div>
        <div class="hero-document">
          <div class="hero-document-top"><span></span><span></span><span></span></div>
          <div class="hero-document-mark"><BrainCircuit :size="39" /></div>
          <i></i><i></i><i></i><div class="hero-document-tag">AI RESEARCH</div>
        </div>
        <div class="hero-floating hero-floating-top"><FileText :size="18" /></div>
        <div class="hero-floating hero-floating-bottom"><CheckCircle2 :size="18" /></div>
      </div>
    </section>

    <section class="dashboard-stats-section" aria-label="آمار حساب">
      <div class="dashboard-section-heading"><div><span class="dashboard-section-eyebrow">OVERVIEW</span><h2>نمای کلی فعالیت</h2><p>آمار تمام صفحات داده‌های حساب شما، نه فقط صفحه اول API</p></div></div>
      <p v-if="loadError" class="dashboard-load-error" role="alert">{{ loadError }}</p>
      <div class="dashboard-stats-grid">
        <article v-for="stat in stats" :key="stat.label" class="dashboard-stat-card">
          <div class="dashboard-stat-top"><span class="dashboard-stat-icon" :class="'tone-' + stat.tone"><component :is="stat.icon" :size="21" /></span><span class="dashboard-stat-caption">{{ stat.detail }}</span></div>
          <strong class="dashboard-stat-value">{{ loading ? "—" : Number(stat.value).toLocaleString("fa-IR") }}</strong>
          <span class="dashboard-stat-label">{{ stat.label }}</span>
        </article>
      </div>
    </section>

    <section class="dashboard-workflow-section">
      <div class="dashboard-section-heading">
        <div><span class="dashboard-section-eyebrow">HOW IT WORKS</span><h2>مسیر تحلیل مقاله</h2><p>سه گام روشن و متصل از ورود مقاله تا گزارش نهایی</p></div>
        <RouterLink to="/analysis/new" class="text-link">شروع کنید <ArrowLeft :size="16" /></RouterLink>
      </div>
      <div class="dashboard-workflow-grid">
        <article v-for="(step, index) in workflow" :key="step.number" class="dashboard-workflow-card">
          <div class="dashboard-workflow-top">
            <span class="dashboard-workflow-icon"><component :is="step.icon" :size="21" /></span>
            <span class="dashboard-step-number">{{ step.number }}</span>
          </div>
          <span class="dashboard-step-eyebrow">{{ step.english }}</span>
          <h3>{{ step.title }}</h3><p>{{ step.description }}</p>
          <span class="dashboard-step-connector" aria-hidden="true">{{ index === workflow.length - 1 ? "✓" : "→" }}</span>
        </article>
      </div>
    </section>

    <section class="dashboard-recent-section">
      <div class="dashboard-section-heading">
        <div><span class="dashboard-section-eyebrow">RECENT ACTIVITY</span><h2>آخرین تحلیل‌ها</h2><p>آخرین درخواست‌های تحلیل در حساب شما</p></div>
        <RouterLink to="/history" class="text-link">همه تحلیل‌ها <ArrowLeft :size="16" /></RouterLink>
      </div>
      <div v-if="loading" class="dashboard-empty-state">در حال دریافت فعالیت‌های شما...</div>
      <div v-else-if="!recentAnalyses.length" class="dashboard-empty-state">
        <FileText :size="27" /><strong>هنوز تحلیلی ثبت نشده است</strong><p>با بارگذاری اولین مقاله، گزارش‌های شما در این بخش نمایش داده می‌شوند.</p>
        <RouterLink to="/analysis/new" class="primary-button">ثبت اولین مقاله</RouterLink>
      </div>
      <div v-else class="recent-list"><AnalysisCard v-for="analysis in recentAnalyses" :key="analysis.id" v-bind="analysis" /></div>
    </section>
  </div>
</template>

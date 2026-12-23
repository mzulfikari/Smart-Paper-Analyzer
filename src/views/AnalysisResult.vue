<script setup>
import { computed, onMounted, onUnmounted, ref, watch } from "vue";
import { useRoute } from "vue-router";
import { FileText, ChevronLeft, Quote, Info, RefreshCw, ShieldCheck } from "lucide-vue-next";
import { useTheme } from "../composables/useTheme";
import api, { getApiErrorMessage } from "../services/api";
import "../assets/styles/workspace.css";

const route = useRoute();
const activeSection = ref(0);
const { preferences } = useTheme();
const analysis = ref(null);
const paper = ref(null);
const loading = ref(true);
const error = ref("");
let pollTimer = null;
let requestInFlight = false;
let reloadAfterFlight = false;

const sectionDefinitions = [
  ["research_problem", "مسئله پژوهش", "Research Problem"],
  ["research_objectives", "اهداف پژوهش", "Research Objectives"],
  ["methodology", "روش‌شناسی", "Methodology"],
  ["main_findings", "یافته‌های اصلی", "Main Findings"],
  ["limitations", "محدودیت‌ها", "Limitations"],
];

const sections = computed(() => {
  const result = analysis.value?.result;
  if (!result) return [];
  return sectionDefinitions.map(([key, title, english]) => {
    const data = result[key] || {};
    if (key !== "limitations") {
      return {
        key, title, english, status: data.status || "unclear",
        summary: data.summary || "",
        evidence: data.evidence || [],
      };
    }
    const author = (data.author_stated || []).map((item) => ({ ...item, source: "ذکرشده توسط نویسنده" }));
    const inferred = (data.model_inferred || []).map((item) => ({ ...item, source: "برداشت مدل" }));
    return {
      key, title, english, status: data.status || "unclear",
      summary: [...author, ...inferred].map((item) => item.summary).filter(Boolean).join("\n\n"),
      evidence: [...author, ...inferred].flatMap((item) => (item.evidence || []).map((evidence) => ({ ...evidence, source: item.source }))),
      details: [...author, ...inferred],
    };
  });
});

const currentSection = computed(() => sections.value[activeSection.value] || null);
const analysisStatusLabel = computed(() => ({
  pending: "در انتظار پردازش", processing: "در حال پردازش",
  completed: "تکمیل‌شده", failed: "ناموفق",
})[analysis.value?.status] || "نامشخص");

function sectionStatus(status) {
  return ({ reported: "در متن مقاله گزارش شده", not_reported: "در مقاله گزارش نشده", unclear: "اطلاعات نامشخص است" })[status] || "وضعیت نامشخص";
}

function goToSection(index) {
  activeSection.value = Math.min(Math.max(index, 0), Math.max(sections.value.length - 1, 0));
}

async function loadAnalysis() {
  if (requestInFlight) {
    reloadAfterFlight = true;
    return;
  }
  requestInFlight = true;
  const requestedId = route.params.id;
  loading.value = true;
  error.value = "";
  try {
    const response = await api.get(`/analyses/${requestedId}/`);
    if (requestedId !== route.params.id) return;
    analysis.value = response.data;
    const paperResponse = await api.get(`/papers/${response.data.paper_id}/`);
    if (requestedId !== route.params.id) return;
    paper.value = paperResponse.data;
    if (analysis.value.status === "completed" || analysis.value.status === "failed") {
      if (pollTimer) clearInterval(pollTimer);
      pollTimer = null;
    }
  } catch (exception) {
    error.value = getApiErrorMessage(exception);
  } finally {
    loading.value = false;
    requestInFlight = false;
    if (reloadAfterFlight) {
      reloadAfterFlight = false;
      void loadAnalysis();
    }
  }
}

function startPolling() {
  if (pollTimer) clearInterval(pollTimer);
  pollTimer = setInterval(() => {
    if (["pending", "processing"].includes(analysis.value?.status)) loadAnalysis();
    else {
      clearInterval(pollTimer);
      pollTimer = null;
    }
  }, 5000);
}

onMounted(async () => {
  await loadAnalysis();
  if (["pending", "processing"].includes(analysis.value?.status)) startPolling();
});
watch(() => route.params.id, async () => {
  if (pollTimer) clearInterval(pollTimer);
  pollTimer = null;
  analysis.value = null;
  paper.value = null;
  activeSection.value = 0;
  await loadAnalysis();
  if (["pending", "processing"].includes(analysis.value?.status)) startPolling();
});
onUnmounted(() => { if (pollTimer) clearInterval(pollTimer); });
</script>

<template>
  <div class="result-page">
    <div class="page-intro result-intro">
      <span class="eyebrow"><FileText :size="15" /> گزارش تحلیل</span>
      <h1>نتیجه تحلیل مقاله</h1>
      <p>شناسه تحلیل: {{ route.params.id }}</p>
    </div>

    <p v-if="error" class="dashboard-load-error" role="alert">{{ error }}</p>
    <div v-if="loading && !analysis" class="dashboard-empty-state">در حال دریافت گزارش تحلیل...</div>
    <template v-else-if="analysis">
      <div class="result-summary">
        <div class="result-file-icon"><FileText :size="26" /></div>
        <div class="result-summary-copy">
          <strong>{{ paper?.title || "مقاله پژوهشی" }}</strong>
          <p>گزارش ساختاریافته · {{ analysis.scope === "abstract_only" ? "تحلیل بر اساس چکیده یا متن جزئی" : "تحلیل بر اساس متن کاملِ استخراج‌شده" }}</p>
        </div>
        <span class="status-badge" :class="analysis.status">{{ analysisStatusLabel }}</span>
      </div>
      <div v-if="analysis.status === 'completed'" class="result-metadata-grid" aria-label="مشخصات گزارش">
        <div><span>بخش‌های گزارش</span><strong>۵ محور</strong></div>
        <div><span>شواهد ثبت‌شده</span><strong>{{ sections.reduce((total, section) => total + section.evidence.length, 0).toLocaleString("fa-IR") }}</strong></div>
        <div><span>حروف ورودی</span><strong>{{ Number(analysis.input_characters || 0).toLocaleString("fa-IR") }}</strong></div>
        <div><span>سطح جزئیات</span><strong>{{ ({ concise: "خلاصه", balanced: "متعادل", detailed: "کامل" })[analysis.detail_level] || "متعادل" }}</strong></div>
        <div><span>نسخه پرامپت</span><strong>{{ analysis.prompt_version || "—" }}</strong></div>
      </div>

      <div v-if="analysis.status === 'pending' || analysis.status === 'processing'" class="result-state-message" role="status">
        <RefreshCw :size="20" /><div><strong>تحلیل در حال انجام است</strong><p>این صفحه به‌صورت خودکار وضعیت درخواست را به‌روزرسانی می‌کند.</p></div>
      </div>
      <div v-else-if="analysis.status === 'failed'" class="result-state-message result-state-error" role="alert">
        <Info :size="20" /><div><strong>اجرای تحلیل ناموفق بود</strong><p>کد خطا: {{ analysis.error_code || "نامشخص" }}. می‌توانید بعداً درخواست جدیدی ثبت کنید.</p></div>
      </div>
      <div v-else-if="analysis.status === 'completed' && sections.length" class="result-layout">
        <aside class="result-navigation" aria-label="بخش‌های گزارش">
          <h3>بخش‌های تحلیل</h3>
          <button v-for="(section, index) in sections" :key="section.key" type="button"
            :class="{ active: activeSection === index }" :aria-current="activeSection === index ? 'step' : undefined"
            @click="goToSection(index)"><span>{{ (index + 1).toLocaleString("fa-IR") }}</span>{{ section.title }}</button>
        </aside>

        <section class="result-content" aria-live="polite">
          <article v-if="currentSection" class="result-section">
            <div class="result-section-heading"><div><span>بخش {{ (activeSection + 1).toLocaleString("fa-IR") }} از ۵</span><h2>{{ currentSection.title }}</h2><p>{{ currentSection.english }}</p></div></div>
            <div class="result-text"><h3>خلاصه تحلیل</h3><p v-if="currentSection.summary">{{ currentSection.summary }}</p><p v-else>{{ sectionStatus(currentSection.status) }}</p></div>
            <div v-if="currentSection.details?.length" class="limitation-detail-list">
              <article v-for="(detail, index) in currentSection.details" :key="`${detail.source}-${index}`" class="limitation-detail-item">
                <span class="limitation-source-tag" :class="detail.source === 'ذکرشده توسط نویسنده' ? 'source-author' : 'source-inferred'">{{ detail.source }}</span>
                <p>{{ detail.summary }}</p>
              </article>
            </div>
            <div class="result-section-status"><ShieldCheck :size="16" /> {{ sectionStatus(currentSection.status) }}</div>
            <div v-if="preferences.showEvidence && currentSection.evidence.length" class="evidence-box">
              <div class="evidence-heading"><Quote :size="19" /><strong>شواهد از متن مقاله</strong></div>
              <div v-for="(item, index) in currentSection.evidence" :key="index" class="result-evidence-item">
                <blockquote>{{ item.quote }}</blockquote>
                <span v-if="preferences.showPageNumbers && item.page_number" class="page-reference">صفحه {{ item.page_number.toLocaleString("fa-IR") }}</span>
                <small v-if="item.source">{{ item.source }}</small>
              </div>
            </div>
            <p v-else-if="preferences.showEvidence" class="result-no-evidence"><Info :size="16" /> برای این بخش شاهد مستقیمی در خروجی ثبت نشده است.</p>
            <div class="result-navigation-actions">
              <button class="secondary-button" type="button" :disabled="activeSection === 0" @click="goToSection(activeSection - 1)">بخش قبلی</button>
              <button class="primary-button" type="button" :disabled="activeSection === sections.length - 1" @click="goToSection(activeSection + 1)">بخش بعدی <ChevronLeft :size="17" /></button>
            </div>
          </article>
        </section>
      </div>
      <div v-else-if="analysis.status === 'completed'" class="result-state-message"><Info :size="20" /><div><strong>ساختار گزارش در دسترس نیست</strong><p>نتیجه ذخیره‌شده با قرارداد فعلی پنج‌بخشی سازگار نیست.</p></div></div>
    </template>
    <div v-if="analysis" class="result-refresh-row"><button type="button" class="secondary-button" @click="loadAnalysis"><RefreshCw :size="15" /> به‌روزرسانی وضعیت</button></div>
  </div>
</template>

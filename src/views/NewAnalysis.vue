<script setup>
import { computed, ref } from "vue";
import { useRouter } from "vue-router";
import {
  AlertCircle, ArrowLeft, ArrowRight, BookOpen, CheckCircle2,
  ClipboardCheck, FileText, Info, Languages, ShieldCheck, Sparkles,
} from "lucide-vue-next";
import FileUploader from "../components/FileUploader.vue";
import api, { getApiErrorMessage } from "../services/api";
import { useTheme } from "../composables/useTheme";
import "../assets/styles/new-analysis.css";

const router = useRouter();
const { preferences } = useTheme();
const selectedFile = ref(null);
const articleText = ref("");
const language = ref(preferences.analysisLanguage || "auto");
const title = ref("");
const statusMessage = ref("");
const messageType = ref("info");
const isReady = ref(false);
const isSubmitting = ref(false);

const inputSummary = computed(() => {
  if (selectedFile.value) {
    return { label: "فایل PDF انتخاب شده", value: selectedFile.value.name, detail: `${(selectedFile.value.size / 1024 / 1024).toFixed(2)} MB` };
  }
  const trimmedText = articleText.value.trim();
  if (trimmedText) {
    return { label: "متن وارد شده", value: `${trimmedText.length.toLocaleString("fa-IR")} کاراکتر`, detail: "متن آماده ارسال به حساب شماست" };
  }
  return null;
});

function clearFeedback() {
  statusMessage.value = "";
  messageType.value = "info";
  isReady.value = false;
}

function handleFile(file) {
  selectedFile.value = file;
  if (file) articleText.value = "";
  clearFeedback();
}

function handleText(value) {
  articleText.value = value;
  if (value.trim()) selectedFile.value = null;
  clearFeedback();
}

function handleFileError(message) {
  statusMessage.value = message;
  messageType.value = "error";
  isReady.value = false;
}

function validateInput() {
  if (!selectedFile.value && !articleText.value.trim()) {
    statusMessage.value = "برای ادامه، فایل PDF انتخاب کنید یا متن مقاله را وارد کنید.";
    messageType.value = "error";
    return false;
  }
  if (articleText.value.trim() && articleText.value.trim().length < 80) {
    statusMessage.value = "متن واردشده بسیار کوتاه است. لطفاً متن مقاله یا چکیده کامل‌تری وارد کنید.";
    messageType.value = "error";
    return false;
  }
  return true;
}

async function waitForPaper(paperId) {
  for (let attempt = 0; attempt < 30; attempt += 1) {
    await new Promise((resolve) => setTimeout(resolve, 2000));
    const response = await api.get(`/papers/${paperId}/`);
    if (response.data.status === "completed") return response.data;
    if (response.data.status === "failed") throw new Error("استخراج متن PDF ناموفق بود. لطفاً فایل متنی و قابل‌خواندن دیگری انتخاب کنید.");
  }
  throw new Error("استخراج متن مقاله بیش از زمان معمول طول کشید. وضعیت مقاله در حساب شما ذخیره شده است؛ بعداً دوباره تلاش کنید.");
}

async function submitAnalysis() {
  if (!validateInput() || isSubmitting.value) return;
  isSubmitting.value = true;
  statusMessage.value = "در حال ارسال مقاله به حساب شما...";
  messageType.value = "info";
  isReady.value = false;

  try {
    let paperResponse;
    if (selectedFile.value) {
      const payload = new FormData();
      payload.append("file", selectedFile.value);
      payload.append("title", title.value.trim());
      payload.append("language", language.value);
      paperResponse = await api.post("/papers/", payload);
    } else {
      paperResponse = await api.post("/papers/", {
        text: articleText.value.trim(),
        title: title.value.trim(),
        language: language.value,
      });
    }

    let paper = paperResponse.data;
    if (paper.status === "pending" || paper.status === "processing") {
      statusMessage.value = "مقاله ثبت شد؛ در حال استخراج متن PDF...";
      paper = await waitForPaper(paper.id);
    }
    isReady.value = true;
    statusMessage.value = "مقاله با موفقیت در حساب شما ذخیره شد. در حال آماده‌سازی درخواست تحلیل...";
    const analysisResponse = await api.post(`/papers/${paper.id}/analyses/`, { detail_level: preferences.detailLevel || "balanced" });
    await router.push({ name: "analysis-result", params: { id: analysisResponse.data.id } });
  } catch (error) {
    const providerUnavailable = error.status === 503 && error.details?.code === "analysis_provider_unavailable";
    if (providerUnavailable) {
      statusMessage.value = "مقاله در حساب شما ذخیره شد، اما سرویس هوش مصنوعی هنوز در Backend پیکربندی نشده است. پس از تأیید تنظیمات رسمی ارائه‌دهنده، می‌توانید درخواست تحلیل را دوباره ثبت کنید.";
      messageType.value = "info";
      isReady.value = true;
    } else {
      statusMessage.value = error.message || getApiErrorMessage(error);
      messageType.value = "error";
    }
  } finally {
    isSubmitting.value = false;
  }
}
</script>

<template>
  <div class="new-analysis-page">
    <header class="na-page-heading">
      <div class="na-heading-copy">
        <span class="na-eyebrow"><Sparkles :size="16" /> فضای تحلیل پژوهش</span>
        <h1>تحلیل مقاله جدید</h1>
        <p>مقاله علمی خود را وارد کنید تا برای تحلیل ساختاریافته در پنج محور آماده شود.</p>
      </div>
      <RouterLink to="/" class="na-back-link"><ArrowRight :size="17" /> بازگشت به داشبورد</RouterLink>
    </header>

    <div class="na-intro-banner">
      <div class="na-intro-icon"><BookOpen :size="25" /></div>
      <div><strong>از مقاله تا درک ساختاریافته</strong><p>فایل PDF یا متن مقاله را اضافه کنید. پس از ارسال، مقاله در حساب شما ذخیره و برای تحلیل آماده می‌شود.</p></div>
      <div class="na-intro-status"><ShieldCheck :size="17" /> ورود امن به حساب</div>
    </div>

    <div class="na-layout">
      <main class="na-main-column">
        <section class="na-card na-input-card" aria-labelledby="paper-details-title">
          <div class="na-section-heading"><div class="na-step-index">۱</div><div><span class="na-section-kicker">PAPER DETAILS</span><h2 id="paper-details-title">اطلاعات مقاله</h2><p>مشخصات مقاله را وارد کنید؛ عنوان مقاله اختیاری است.</p></div></div>
          <div class="na-fields-grid">
            <div class="na-field na-field-wide">
              <label for="paper-title">عنوان مقاله <span>اختیاری</span></label>
              <input id="paper-title" v-model="title" type="text" maxlength="250" autocomplete="off" placeholder="برای مثال: A Survey on Large Language Models" @input="clearFeedback" />
              <small>حداکثر ۲۵۰ کاراکتر</small>
            </div>
            <div class="na-field">
              <label for="paper-language">زبان مقاله</label>
              <div class="na-select-wrap"><Languages :size="18" /><select id="paper-language" v-model="language" @change="clearFeedback"><option value="auto">تشخیص خودکار</option><option value="fa">فارسی</option><option value="en">انگلیسی</option></select></div>
              <small>زبان متن مقاله را انتخاب کنید.</small>
            </div>
          </div>
        </section>

        <section class="na-card na-content-card" aria-labelledby="paper-content-title">
          <div class="na-section-heading"><div class="na-step-index">۲</div><div><span class="na-section-kicker">PAPER CONTENT</span><h2 id="paper-content-title">محتوای مقاله</h2><p>یکی از دو روش زیر را برای واردکردن محتوای مقاله انتخاب کنید.</p></div></div>
          <FileUploader @file-selected="handleFile" @text-changed="handleText" @file-error="handleFileError" />

          <div v-if="statusMessage" class="na-feedback" :class="messageType" :role="messageType === 'error' ? 'alert' : 'status'" :aria-live="messageType === 'error' ? 'assertive' : 'polite'">
            <CheckCircle2 v-if="messageType === 'success'" :size="19" /><AlertCircle v-else-if="messageType === 'error'" :size="19" /><Info v-else :size="19" /><span>{{ statusMessage }}</span>
          </div>

          <div v-if="inputSummary" class="na-input-summary" :class="{ ready: isReady }">
            <div class="na-summary-icon"><CheckCircle2 v-if="isReady" :size="20" /><FileText v-else :size="20" /></div>
            <div class="na-summary-copy"><strong>{{ isReady ? "مقاله در حساب ذخیره شده" : inputSummary.label }}</strong><span>{{ inputSummary.value }}</span><small>{{ inputSummary.detail }}</small></div>
            <span v-if="isReady" class="na-ready-tag">ثبت‌شده</span>
          </div>

          <div class="na-form-actions">
            <RouterLink to="/" class="na-secondary-action"><ArrowRight :size="17" /> انصراف</RouterLink>
            <button type="button" class="na-primary-action" :disabled="isSubmitting" @click="submitAnalysis">
              <ClipboardCheck :size="18" /> {{ isSubmitting ? "در حال ارسال..." : "ارسال مقاله و آغاز تحلیل" }} <ArrowLeft :size="17" />
            </button>
          </div>
          <p class="na-action-footnote">مقاله به حساب کاربری شما متصل می‌شود. اجرای تحلیل فقط در صورت آماده‌بودن سرویس هوش مصنوعی انجام خواهد شد.</p>
        </section>
      </main>

      <aside class="na-side-column">
        <section class="na-card na-output-card">
          <div class="na-aside-heading"><div class="na-aside-icon"><FileText :size="22" /></div><div><span class="na-section-kicker">ANALYSIS STRUCTURE</span><h2>چه چیزی دریافت می‌کنید؟</h2></div></div>
          <p class="na-aside-description">گزارش نهایی مقاله در پنج محور مستقل و قابل بررسی سازمان‌دهی خواهد شد:</p>
          <ol class="na-analysis-list">
            <li><span>۰۱</span><div><strong>مسئله پژوهش</strong><small>Research Problem</small></div></li>
            <li><span>۰۲</span><div><strong>اهداف پژوهش</strong><small>Research Objectives</small></div></li>
            <li><span>۰۳</span><div><strong>روش‌شناسی</strong><small>Methodology</small></div></li>
            <li><span>۰۴</span><div><strong>یافته‌های اصلی</strong><small>Main Findings</small></div></li>
            <li><span>۰۵</span><div><strong>محدودیت‌ها</strong><small>Limitations</small></div></li>
          </ol>
          <div class="na-evidence-note"><ShieldCheck :size="19" /><div><strong>مبتنی بر شواهد مقاله</strong><p>اطلاعات ناموجود یا مبهم نباید به‌صورت حدس و واقعیت قطعی نمایش داده شوند.</p></div></div>
        </section>
        <section class="na-card na-guidance-card">
          <div class="na-guidance-title"><Info :size="19" /><strong>راهنمای ورود مقاله</strong></div>
          <ul><li>برای PDF، فایل متنی و قابل‌خواندن انتخاب کنید.</li><li>برای متن مستقیم، چکیده کامل یا متن مقاله را وارد کنید.</li><li>در این نسخه، OCR و استخراج محتوای اسکن‌شده فعال نیست.</li></ul>
          <div class="na-limit-line"><span>فرمت مجاز</span><strong>PDF</strong></div>
          <div class="na-limit-line"><span>حداکثر حجم فایل</span><strong>۲۰ مگابایت</strong></div>
        </section>
      </aside>
    </div>
  </div>
</template>

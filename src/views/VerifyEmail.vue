<script setup>
import { computed, ref } from "vue";
import { useRouter } from "vue-router";
import { MailCheck, ArrowLeft, RefreshCw } from "lucide-vue-next";
import BrandLogo from "../components/BrandLogo.vue";
import api, { getApiErrorMessage } from "../services/api";
import "../assets/styles/auth.css";

const router = useRouter();
const email = ref(sessionStorage.getItem("smart-paper-analyzer:pending-email") || "");
const code = ref("");
const loading = ref(false);
const resending = ref(false);
const message = ref("");
const error = ref("");
const canSubmit = computed(() => /^\d{6}$/.test(code.value));

async function verify() {
  error.value = "";
  message.value = "";
  loading.value = true;
  try {
    await api.post("/auth/verify-email/", { email: email.value, code: code.value });
    sessionStorage.removeItem("smart-paper-analyzer:pending-email");
    message.value = "ایمیل تأیید شد. اکنون می‌توانید وارد شوید.";
    setTimeout(() => router.replace({ name: "login" }), 900);
  } catch (exception) {
    error.value = getApiErrorMessage(exception);
  } finally {
    loading.value = false;
  }
}

async function resend() {
  error.value = "";
  message.value = "";
  resending.value = true;
  try {
    const response = await api.post("/auth/resend-verification/", { email: email.value });
    message.value = response.data.detail;
  } catch (exception) {
    error.value = getApiErrorMessage(exception);
  } finally {
    resending.value = false;
  }
}
</script>

<template>
  <main class="auth-page">
    <section class="auth-card">
      <RouterLink to="/login" class="auth-brand"><BrandLogo /></RouterLink>
      <div class="auth-icon-large"><MailCheck :size="30" /></div>
      <div class="auth-heading">
        <span class="auth-eyebrow">EMAIL VERIFICATION</span>
        <h1>ایمیل خود را تأیید کنید</h1>
        <p>کد شش‌رقمی ارسال‌شده به ایمیل را وارد کنید تا حساب شما فعال شود.</p>
      </div>
      <form class="auth-form" @submit.prevent="verify">
        <label for="verify-email">آدرس ایمیل</label>
        <div class="auth-input-wrap"><input id="verify-email" v-model="email" type="email" required autocomplete="email" /></div>
        <label for="verify-code">کد تأیید</label>
        <div class="auth-input-wrap auth-code-wrap"><input id="verify-code" v-model="code" type="text" inputmode="numeric" pattern="[0-9]{6}" maxlength="6" autocomplete="one-time-code" required placeholder="۰۰۰۰۰۰" dir="ltr" /></div>
        <p v-if="error" class="auth-alert" role="alert">{{ error }}</p>
        <p v-if="message" class="auth-success" role="status">{{ message }}</p>
        <button class="auth-submit" type="submit" :disabled="loading || !canSubmit">{{ loading ? "در حال بررسی..." : "تأیید ایمیل" }} <ArrowLeft :size="17" /></button>
      </form>
      <button class="auth-resend" type="button" :disabled="resending || !email" @click="resend"><RefreshCw :size="16" /> {{ resending ? "در حال ارسال..." : "ارسال دوباره کد" }}</button>
      <p class="auth-switch"><RouterLink to="/login">بازگشت به صفحه ورود</RouterLink></p>
    </section>
  </main>
</template>

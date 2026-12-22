<script setup>
import { ref } from "vue";
import { useRouter } from "vue-router";
import { UserRound, Mail, LockKeyhole, ArrowLeft } from "lucide-vue-next";
import BrandLogo from "../components/BrandLogo.vue";
import api, { getApiErrorMessage } from "../services/api";
import "../assets/styles/auth.css";

const router = useRouter();
const form = ref({ first_name: "", last_name: "", username: "", email: "", password: "" });
const loading = ref(false);
const error = ref("");

async function submit() {
  error.value = "";
  loading.value = true;
  try {
    const response = await api.post("/auth/register/", form.value);
    sessionStorage.setItem("smart-paper-analyzer:pending-email", response.data.email);
    await router.push({ name: "verify-email" });
  } catch (exception) {
    const details = exception.details;
    if (details && typeof details === "object") {
      const firstError = Object.values(details).flat()[0];
      error.value = typeof firstError === "string" ? firstError : getApiErrorMessage(exception);
    } else error.value = getApiErrorMessage(exception);
  } finally {
    loading.value = false;
  }
}
</script>

<template>
  <main class="auth-page">
    <section class="auth-card auth-card-wide">
      <RouterLink to="/login" class="auth-brand"><BrandLogo /></RouterLink>
      <div class="auth-heading">
        <span class="auth-eyebrow">CREATE YOUR ACCOUNT</span>
        <h1>حساب پژوهشی خود را بسازید</h1>
        <p>پس از ثبت اطلاعات، یک کد شش‌رقمی برای تأیید ایمیل دریافت می‌کنید.</p>
      </div>
      <form class="auth-form" @submit.prevent="submit">
        <div class="auth-two-columns">
          <div><label for="register-first">نام</label><div class="auth-input-wrap"><UserRound :size="18" /><input id="register-first" v-model="form.first_name" autocomplete="given-name" required placeholder="نام" /></div></div>
          <div><label for="register-last">نام خانوادگی</label><div class="auth-input-wrap"><UserRound :size="18" /><input id="register-last" v-model="form.last_name" autocomplete="family-name" required placeholder="نام خانوادگی" /></div></div>
        </div>
        <label for="register-username">نام کاربری</label>
        <div class="auth-input-wrap"><UserRound :size="18" /><input id="register-username" v-model="form.username" autocomplete="username" required minlength="3" placeholder="نام کاربری" /></div>
        <label for="register-email">ایمیل</label>
        <div class="auth-input-wrap"><Mail :size="18" /><input id="register-email" v-model="form.email" type="email" autocomplete="email" required placeholder="name@example.com" /></div>
        <label for="register-password">گذرواژه</label>
        <div class="auth-input-wrap"><LockKeyhole :size="18" /><input id="register-password" v-model="form.password" type="password" autocomplete="new-password" required minlength="8" placeholder="حداقل ۸ نویسه" /></div>
        <p v-if="error" class="auth-alert" role="alert">{{ error }}</p>
        <button class="auth-submit" type="submit" :disabled="loading">{{ loading ? "در حال ایجاد حساب..." : "ایجاد حساب و ارسال کد" }} <ArrowLeft :size="17" /></button>
      </form>
      <p class="auth-switch">قبلاً حساب ساخته‌اید؟ <RouterLink to="/login">ورود</RouterLink></p>
    </section>
  </main>
</template>

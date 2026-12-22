<script setup>
import { ref } from "vue";
import { useRoute, useRouter } from "vue-router";
import { Eye, EyeOff, LockKeyhole, Mail, ArrowLeft } from "lucide-vue-next";
import BrandLogo from "../components/BrandLogo.vue";
import { signIn } from "../services/auth";
import { getApiErrorMessage } from "../services/api";
import "../assets/styles/auth.css";

const route = useRoute();
const router = useRouter();
const username = ref("");
const password = ref("");
const showPassword = ref(false);
const loading = ref(false);
const error = ref("");

async function submit() {
  error.value = "";
  loading.value = true;
  try {
    await signIn(username.value.trim(), password.value);
    await router.replace(typeof route.query.next === "string" ? route.query.next : "/");
  } catch (exception) {
    error.value = exception.status === 401
      ? "اطلاعات ورود صحیح نیست یا ایمیل شما هنوز تأیید نشده است."
      : getApiErrorMessage(exception);
  } finally {
    loading.value = false;
  }
}
</script>

<template>
  <main class="auth-page">
    <section class="auth-card">
      <RouterLink to="/" class="auth-brand"><BrandLogo /></RouterLink>
      <div class="auth-heading">
        <span class="auth-eyebrow">WELCOME BACK</span>
        <h1>به فضای پژوهشی خود وارد شوید</h1>
        <p>برای مشاهده مقالات و ادامه تحلیل‌ها، وارد حساب کاربری شوید.</p>
      </div>
      <form class="auth-form" @submit.prevent="submit">
        <label for="login-username">ایمیل یا نام کاربری</label>
        <div class="auth-input-wrap">
          <Mail :size="18" />
          <input id="login-username" v-model="username" type="text" autocomplete="username" required placeholder="name@example.com" />
        </div>
        <label for="login-password">گذرواژه</label>
        <div class="auth-input-wrap">
          <LockKeyhole :size="18" />
          <input id="login-password" v-model="password" :type="showPassword ? 'text' : 'password'" autocomplete="current-password" required placeholder="گذرواژه حساب" />
          <button type="button" class="auth-visibility" :aria-label="showPassword ? 'پنهان‌کردن گذرواژه' : 'نمایش گذرواژه'" @click="showPassword = !showPassword">
            <EyeOff v-if="showPassword" :size="18" /><Eye v-else :size="18" />
          </button>
        </div>
        <p v-if="error" class="auth-alert" role="alert">{{ error }}</p>
        <button class="auth-submit" type="submit" :disabled="loading">
          {{ loading ? "در حال ورود..." : "ورود به حساب" }} <ArrowLeft :size="17" />
        </button>
      </form>
      <p class="auth-switch">حساب کاربری ندارید؟ <RouterLink to="/register">ایجاد حساب جدید</RouterLink></p>
      <p class="auth-footnote">با ورود، به محیط شخصی تحلیل مقالات خود دسترسی خواهید داشت.</p>
    </section>
  </main>
</template>

import { createRouter, createWebHistory } from "vue-router";
import { initializeSession } from "../services/auth";
import Dashboard from "../views/Dashboard.vue";
import NewAnalysis from "../views/NewAnalysis.vue";
import AnalysisResult from "../views/AnalysisResult.vue";
import History from "../views/History.vue";
import Settings from "../views/Settings.vue";
import Login from "../views/Login.vue";
import Register from "../views/Register.vue";
import VerifyEmail from "../views/VerifyEmail.vue";
import NotFound from "../views/NotFound.vue";

const routes = [
  { path: "/login", name: "login", component: Login, meta: { title: "ورود", public: true, guestOnly: true } },
  { path: "/register", name: "register", component: Register, meta: { title: "ایجاد حساب", public: true, guestOnly: true } },
  { path: "/verify-email", name: "verify-email", component: VerifyEmail, meta: { title: "تأیید ایمیل", public: true, guestOnly: true } },
  { path: "/", name: "dashboard", component: Dashboard, meta: { title: "داشبورد", requiresAuth: true } },
  { path: "/analysis/new", name: "new-analysis", component: NewAnalysis, meta: { title: "تحلیل مقاله جدید", requiresAuth: true } },
  { path: "/analysis/:id", name: "analysis-result", component: AnalysisResult, meta: { title: "نتیجه تحلیل", requiresAuth: true } },
  { path: "/history", name: "history", component: History, meta: { title: "تاریخچه تحلیل‌ها", requiresAuth: true } },
  { path: "/settings", name: "settings", component: Settings, meta: { title: "تنظیمات", requiresAuth: true } },
  { path: "/:pathMatch(.*)*", name: "not-found", component: NotFound, meta: { title: "صفحه پیدا نشد", requiresAuth: true } },
];

const router = createRouter({
  history: createWebHistory(),
  routes,
  scrollBehavior: () => ({ top: 0 }),
});

if (typeof window !== "undefined") {
  window.addEventListener("spa:auth-expired", () => router.replace({ name: "login" }));
}

router.beforeEach(async (to) => {
  const authenticated = await initializeSession();
  if (to.meta.requiresAuth && !authenticated) {
    return { name: "login", query: { next: to.fullPath } };
  }
  if (to.meta.guestOnly && authenticated) return { name: "dashboard" };
  return true;
});

export default router;

import { createRouter, createWebHistory } from 'vue-router'
import Dashboard from '../views/Dashboard.vue'
import NewAnalysis from '../views/NewAnalysis.vue'
import AnalysisResult from '../views/AnalysisResult.vue'
import History from '../views/History.vue'
import Settings from '../views/Settings.vue'
import NotFound from '../views/NotFound.vue'

const routes = [
  { path: '/', name: 'dashboard', component: Dashboard, meta: { title: 'داشبورد' } },
  { path: '/analysis/new', name: 'new-analysis', component: NewAnalysis, meta: { title: 'تحلیل مقاله جدید' } },
  { path: '/analysis/:id', name: 'analysis-result', component: AnalysisResult, meta: { title: 'نتیجه تحلیل' } },
  { path: '/history', name: 'history', component: History, meta: { title: 'تاریخچه تحلیل‌ها' } },
  { path: '/settings', name: 'settings', component: Settings, meta: { title: 'تنظیمات' } },
  { path: '/:pathMatch(.*)*', name: 'not-found', component: NotFound, meta: { title: 'صفحه پیدا نشد' } },
]

export default createRouter({
  history: createWebHistory(),
  routes,
  scrollBehavior: () => ({ top: 0 }),
})

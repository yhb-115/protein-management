// 前端路由：网址 → 显示哪个页面组件
import { createRouter, createWebHistory } from 'vue-router'

import LoginView from '../views/LoginView.vue'
import RegisterView from '../views/RegisterView.vue'
import TodayView from '../views/TodayView.vue'
import FoodsView from '../views/FoodsView.vue'
import StatsView from '../views/StatsView.vue'
import SettingsView from '../views/SettingsView.vue'

const routes = [
  // meta.public = true 表示不用登录也能进
  { path: '/login', name: 'login', component: LoginView, meta: { public: true, title: '登录' } },
  { path: '/register', name: 'register', component: RegisterView, meta: { public: true, title: '注册' } },
  { path: '/', name: 'today', component: TodayView, meta: { title: '今日记录' } },
  { path: '/foods', name: 'foods', component: FoodsView, meta: { title: '食物库' } },
  { path: '/stats', name: 'stats', component: StatsView, meta: { title: '历史统计' } },
  { path: '/settings', name: 'settings', component: SettingsView, meta: { title: '目标设置' } },
  // 其他乱七八糟的网址一律回首页
  { path: '/:pathMatch(.*)*', redirect: '/' }
]

const router = createRouter({
  history: createWebHistory(),
  routes
})

// 全局路由守卫：没登录（没有 token）就只能去公开页面，否则跳去登录页
router.beforeEach((to) => {
  const token = localStorage.getItem('token')
  if (!to.meta.public && !token) {
    return { path: '/login', query: { redirect: to.fullPath } }
  }
  if (to.path === '/login' && token) {
    return { path: '/' }
  }
})

export default router
<script setup>
// 登录页（组长 A 已写好，也是李乐写注册页时的参考模板）
import { ref } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import { authApi } from '../api'

const route = useRoute()
const router = useRouter()

// v-model 绑定的变量：输入框里打什么，这里就跟着变
const username = ref('demo') // 默认填好演示账号，方便演示
const password = ref('demo')
const error = ref('')
const loading = ref(false)

async function handleLogin() {
  error.value = ''
  if (!username.value.trim() || !password.value) {
    error.value = '请输入用户名和密码'
    return
  }

  loading.value = true
  try {
    // 调后端登录接口 → 返回 { access_token, token_type, user }
    const data = await authApi.login(username.value.trim(), password.value)
    // 把"门票"存到浏览器里，之后 api.js 会自动带上它
    localStorage.setItem('token', data.access_token)
    localStorage.setItem('username', data.user.username)
    // 跳到刚才想去的页面（没有就是首页）
    router.push(route.query.redirect || '/')
  } catch (e) {
    error.value = e.message
  } finally {
    loading.value = false
  }
}
</script>

<template>
  <div class="auth-page">
    <form class="card auth-card" @submit.prevent="handleLogin">
      <h1>🥩 蛋白质管理</h1>
      <p class="sub">记录每天吃了多少蛋白质，离目标还差多少</p>

      <div v-if="error" class="error-box">{{ error }}</div>

      <label class="field">
        <span>用户名</span>
        <input v-model="username" class="input" placeholder="请输入用户名" autocomplete="username" />
      </label>

      <label class="field">
        <span>密码</span>
        <input
          v-model="password"
          class="input"
          type="password"
          placeholder="请输入密码"
          autocomplete="current-password"
        />
      </label>

      <button class="btn" style="width: 100%" type="submit" :disabled="loading">
        {{ loading ? '登录中…' : '登录' }}
      </button>

      <p class="muted" style="text-align: center; margin: 16px 0 0">
        还没有账号？
        <router-link to="/register" style="color: var(--green-dark); font-weight: 600">去注册</router-link>
      </p>
      <p class="muted" style="text-align: center; margin: 8px 0 0">演示账号：demo / demo</p>
    </form>
  </div>
</template>
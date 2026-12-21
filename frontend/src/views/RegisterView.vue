<script setup>
// 注册页（李乐，Issue #9）：照着 LoginView.vue 改的
import { ref } from 'vue'
import { useRouter } from 'vue-router'
import { authApi } from '../api'

const router = useRouter()

const username = ref('')
const password = ref('')
const confirm = ref('')
const error = ref('')
const loading = ref(false)

async function handleRegister() {
  error.value = ''
  if (!username.value.trim() || !password.value) {
    error.value = '请输入用户名和密码'
    return
  }
  if (confirm.value !== password.value) {
    error.value = '两次输入的密码不一致'
    return
  }

  loading.value = true
  try {
    await authApi.register(username.value.trim(), password.value)
    alert('注册成功，请登录')
    router.push('/login')
  } catch (e) {
    error.value = e.message
  } finally {
    loading.value = false
  }
}
</script>

<template>
  <div class="auth-page">
    <form class="card auth-card" @submit.prevent="handleRegister">
      <h1>注册账号</h1>
      <p class="sub">注册一个新账号，开始记录每天的蛋白质</p>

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
          autocomplete="new-password"
        />
      </label>

      <label class="field">
        <span>确认密码</span>
        <input
          v-model="confirm"
          class="input"
          type="password"
          placeholder="请再输入一次密码"
          autocomplete="new-password"
        />
      </label>

      <button class="btn" style="width: 100%" type="submit" :disabled="loading">
        {{ loading ? '注册中…' : '注册' }}
      </button>

      <p class="muted" style="text-align: center; margin: 16px 0 0">
        已有账号？
        <router-link to="/login" style="color: var(--green-dark); font-weight: 600">去登录</router-link>
      </p>
    </form>
  </div>
</template>
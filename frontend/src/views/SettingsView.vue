<script setup>
// 目标设置页（叶浩彬，Issue #7）：显示当前用户 + 修改每日蛋白质目标
// authApi.me() → { id, username, daily_goal, created_at }
// authApi.updateGoal(goal) → { id, username, daily_goal }
import { onMounted, ref } from 'vue'
import { authApi } from '../api'

const username = ref('')
const goal = ref(60)
const loading = ref(true)
const saving = ref(false)
const error = ref('')
const message = ref('')

async function loadMe() {
  loading.value = true
  error.value = ''
  try {
    const me = await authApi.me()
    username.value = me.username
    goal.value = me.daily_goal
  } catch (e) {
    error.value = e.message
  } finally {
    loading.value = false
  }
}

async function save() {
  error.value = ''
  message.value = ''

  const value = Number(goal.value)
  if (!value || value <= 0) {
    error.value = '每日目标要填一个大于 0 的数字'
    return
  }

  saving.value = true
  try {
    const res = await authApi.updateGoal(value)
    goal.value = res.daily_goal
    message.value = `保存成功，每日目标已更新为 ${res.daily_goal} g`
  } catch (e) {
    error.value = e.message
  } finally {
    saving.value = false
  }
}

onMounted(() => loadMe())
</script>

<template>
  <section class="card">
    <h2>目标设置</h2>

    <div v-if="error" class="error-box">{{ error }}</div>
    <div v-if="message" class="ok-box">{{ message }}</div>

    <p v-if="loading" class="muted">加载中…</p>
    <form v-else-if="username" @submit.prevent="save">
      <p class="muted" style="margin-top: 0">
        当前用户：<b style="color: var(--text)">{{ username }}</b>
      </p>

      <label class="field">
        <span>每日蛋白质目标（克）</span>
        <input
          v-model="goal"
          class="input"
          style="max-width: 240px"
          type="number"
          min="1"
          step="1"
          placeholder="例如 60"
        />
      </label>

      <button class="btn" type="submit" :disabled="saving">
        {{ saving ? '保存中…' : '保存' }}
      </button>

      <p class="muted" style="margin: 12px 0 0">保存后回到「今日记录」页，进度条会按新的目标计算。</p>
    </form>
  </section>
</template>
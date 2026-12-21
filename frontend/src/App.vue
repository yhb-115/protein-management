<script setup>
import { ref, watch } from 'vue'
import { useRoute, useRouter } from 'vue-router'

const route = useRoute()
const router = useRouter()
const username = ref(localStorage.getItem('username') || '')

// 每次切换页面时重新读一下用户名（登录后要马上显示出来）
watch(
  () => route.fullPath,
  () => {
    username.value = localStorage.getItem('username') || ''
  }
)

function logout() {
  localStorage.removeItem('token')
  localStorage.removeItem('username')
  router.push('/login')
}
</script>

<template>
  <!-- 登录 / 注册页不显示顶部导航 -->
  <template v-if="route.meta.public">
    <router-view />
  </template>

  <template v-else>
    <header class="nav">
      <div class="nav-inner">
        <span class="brand">🥩 蛋白质管理</span>
        <nav class="nav-links">
          <router-link to="/">今日记录</router-link>
          <router-link to="/foods">食物库</router-link>
          <router-link to="/stats">历史统计</router-link>
          <router-link to="/settings">目标设置</router-link>
        </nav>
        <div class="nav-user">
          <span>{{ username }}</span>
          <button class="btn btn-ghost" @click="logout">退出</button>
        </div>
      </div>
    </header>

    <main class="page">
      <router-view />
    </main>
  </template>
</template>
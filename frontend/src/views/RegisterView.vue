<script setup>
// =====================================================================
// 【李乐的任务】注册页 —— Issue #14
// 目标：和登录页长得差不多，但调用的是注册接口，注册成功后跳到登录页。
//
// 要用的东西：
//   import { authApi } from '../api'
//   await authApi.register(username.value, password.value)   // 成功返回 { id, username, message }
//   import { useRouter } from 'vue-router'
//   const router = useRouter();  router.push('/login')
//
// 实现步骤：
//   1. 打开 src/views/LoginView.vue，整段照抄改名为 RegisterView
//   2. 把「登录」字样改成「注册」，把 authApi.login 换成 authApi.register
//   3. 注册成功后不需要存 token，直接 router.push('/login') 跳到登录页
//   4. 加分项：加一个「确认密码」输入框，两次密码不一致就报错
//   5. 路由 /register 已经配好（src/router/index.js），不用改
// 完成后：提 PR，描述写 Closes #14 并贴截图。
// =====================================================================
</script>

<template>
  <div class="auth-page">
    <div class="card auth-card">
      <h1>注册</h1>
      <p class="todo">🚧 这个页面由李乐负责实现（Issue #14）：照着 LoginView.vue 改。</p>
    </div>
  </div>
</template>
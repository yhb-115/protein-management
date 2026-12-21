<script setup>
// =====================================================================
// 【何鑫培的任务】目标设置页 —— Issue #12
// 目标：显示当前用户名，输入新的每日蛋白质目标（克），点保存后调用接口，成功给出提示。
//
// 要用的东西（src/api.js 里已写好）：
//   import { authApi } from '../api'
//   const me = await authApi.me()                     // 返回 { id, username, daily_goal, created_at }
//   const res = await authApi.updateGoal(goal.value)  // 返回 { id, username, daily_goal }
//
// 注意：后端 PUT /api/users/me/goal 由陈梓东实现。B 合并之前点保存会看到 501 提示，这是正常的。
// 实现步骤：
//   1. ref：username('')、goal(60)、message('')、error('')
//   2. onMounted 里调 authApi.me()，把 username 和 daily_goal 填进上面两个变量
//   3. 写 async function save()：先判断 goal > 0 → 调 authApi.updateGoal → 成功后 message = '保存成功'
//   4. 模板：一张卡片 + 显示"当前用户：xxx" + 数字输入框 v-model="goal" + 保存按钮 @click="save" + 提示框
// 完成后：提 PR，描述写 Closes #12 并贴截图。
// =====================================================================
</script>

<template>
  <section class="card">
    <h2>目标设置</h2>
    <p class="todo">🚧 这个页面由何鑫培负责实现（Issue #12）：查看用户名 + 修改每日蛋白质目标。</p>
  </section>
</template>
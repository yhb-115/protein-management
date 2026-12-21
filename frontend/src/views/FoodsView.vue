<script setup>
// =====================================================================
// 【何鑫培的任务】食物库页 —— Issue #11
// 目标：进入页面就显示 51 种食物；可以按名称搜索、按分类筛选。
//
// 要用的东西（都在 src/api.js 里，已经写好）：
//   import { foodApi } from '../api'
//   const data = await foodApi.list(keyword.value, category.value)
//   // data 长这样：
//   // { total: 51,
//   //   items: [{ id: 1, name: '牛肉(瘦)', category: '肉类及禽类', protein_per_100g: 20.3 }, ...],
//   //   categories: ['水果类', '水产类', ...] }
//
// 实现步骤：
//   1. 定义响应式变量：keyword('')、category('')、foods([])、categories([])、loading(true)、error('')
//   2. 写 async function loadFoods()：调用 foodApi.list(...)，把结果存进 foods / categories；
//      用 try / catch / finally，出错时把 e.message 放进 error，最后 loading = false
//   3. onMounted(() => loadFoods()) —— 打开页面时自动加载一次
//   4. 改下面的 <template>：把 🚧 提示换成「搜索输入框 + 分类下拉 + 搜索按钮 + 表格」
//      （搜索框 v-model="keyword"；分类下拉 v-model="category"，用 v-for 渲染 categories，
//        记得加一个 value="" 的「全部分类」选项；按钮 @click="loadFoods"）
//   5. 表格列：名称 / 分类 / 每 100g 蛋白质(g)
//      表格写法参考 src/components/IntakeList.vue；整体页面结构参考 src/views/TodayView.vue
//
// 遇到不会的：把这段注释整个丢给 AI 问「照这个思路给我完整代码并逐行解释」，或问叶浩彬。
// 完成后：在自己的分支提交 → 提 PR，描述里写 Closes #11 并贴浏览器截图。
// =====================================================================
</script>

<template>
  <section class="card">
    <h2>食物库</h2>
    <p class="todo">🚧 这个页面由何鑫培负责实现（Issue #11）：搜索框 + 分类筛选 + 食物表格。</p>
    <p class="muted" style="margin-top: 12px">
      先用演示账号在「今日记录」页看看别人写好的页面，再回来照着改这一页。
    </p>
  </section>
</template>
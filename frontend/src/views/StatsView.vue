<script setup>
// =====================================================================
// 【罗巧敏的任务】历史统计页 —— Issue #15
// 目标：用柱状图展示最近 7 天每天的蛋白质摄入总量。
//
// 要用的东西：
//   import { onMounted, ref } from 'vue'
//   import * as echarts from 'echarts'     // 已装好，直接 import
//   import { statsApi } from '../api'
//   const data = await statsApi.weekly()    // 后端由陈梓东实现，返回：
//   // { items: [{ date: '2026-12-15', total_protein: 12.5 }, ... 共 7 条], goal: 60.0 }
//
// 图表配置可以直接用下面这段（A 写好的）：
//   const chartRef = ref(null)             // 模板里：<div ref="chartRef" style="height: 320px"></div>
//   const chart = echarts.init(chartRef.value)
//   const dates = data.items.map((i) => i.date.slice(5))   // '2026-12-15' → '12-15'
//   const totals = data.items.map((i) => i.total_protein)
//   chart.setOption({
//     tooltip: { trigger: 'axis' },
//     xAxis: { type: 'category', data: dates },
//     yAxis: { type: 'value', name: '蛋白质(g)' },
//     series: [{
//       type: 'bar',
//       data: totals,
//       itemStyle: { color: '#2e9e5b', borderRadius: [6, 6, 0, 0] },
//       markLine: { symbol: 'none', data: [{ yAxis: data.goal, name: '目标' }] }
//     }]
//   })
//
// 实现步骤：
//   1. ref：chartRef、items([])、goal(60)、loading(true)、error('')
//   2. onMounted 里：调 statsApi.weekly() → 用上面的配置画图 → 把 items 存起来给下面表格用
//   3. 模板：卡片 + 加载/错误提示 + <div ref="chartRef" style="height: 320px"></div>
//      + 一个小表格（日期 / 总量(g)），写法参考 src/components/IntakeList.vue
//   4. 后端 B 还没合并时接口会报 501：先自己写一个 7 条的假数据数组把图调出来，等 B 合并后再换真接口
// 完成后：提 PR，描述写 Closes #15 并贴截图。
// =====================================================================
</script>

<template>
  <section class="card">
    <h2>历史统计</h2>
    <p class="todo">🚧 这个页面由罗巧敏负责实现（Issue #15）：最近 7 天柱状图 + 日期列表。</p>
  </section>
</template>
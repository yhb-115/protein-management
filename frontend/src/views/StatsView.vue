
<script setup>
import { onMounted, onBeforeUnmount, ref } from 'vue'
import * as echarts from 'echarts'

const chartRef = ref(null)
const items = ref([])
const goal = ref(60)
const loading = ref(true)
const error = ref('')

let chartInstance = null

// 绘制最近 7 天的蛋白质摄入量柱状图
function drawChart() {
  if (!chartRef.value) return

  // 如果之前已经有图表，先销毁
  if (chartInstance) {
    chartInstance.dispose()
  }

  chartInstance = echarts.init(chartRef.value)

  const dates = items.value.map((i) => i.date.slice(5))
  const totals = items.value.map((i) => i.total_protein)

  chartInstance.setOption({
    tooltip: {
      trigger: 'axis'
    },
    xAxis: {
      type: 'category',
      data: dates
    },
    yAxis: {
      type: 'value',
      name: '蛋白质(g)'
    },
    series: [{
      type: 'bar',
      data: totals,
      itemStyle: {
        color: '#2e9e5b',
        borderRadius: [6, 6, 0, 0]
      },
      markLine: {
        symbol: 'none',
        data: [
          {
            yAxis: goal.value,
            name: '目标'
          }
        ]
      }
    }]
  })
}

// 页面加载后先使用假数据测试
onMounted(() => {
  try {
    const fake = {
      items: [
        { date: '2026-12-19', total_protein: 35 },
        { date: '2026-12-20', total_protein: 48 },
        { date: '2026-12-21', total_protein: 22 },
        { date: '2026-12-22', total_protein: 61 },
        { date: '2026-12-23', total_protein: 40 },
        { date: '2026-12-24', total_protein: 52 },
        { date: '2026-12-25', total_protein: 41 }
      ],
      goal: 60
    }

    items.value = fake.items
    goal.value = fake.goal

    drawChart()
  } catch (e) {
    error.value = e.message
  } finally {
    loading.value = false
  }
})

// 离开页面时销毁图表
onBeforeUnmount(() => {
  if (chartInstance) {
    chartInstance.dispose()
    chartInstance = null
  }
})
</script>

<template>
  <section class="card">
    <h2>历史统计</h2>

    <div v-if="error" class="error-box">
      {{ error }}
    </div>

    <p v-if="loading" class="muted">
      加载中…
    </p >

    <div
      ref="chartRef"
      style="height: 320px; width: 100%;"
    ></div>

    <table
      v-if="items.length"
      class="list"
      style="margin-top: 16px"
    >
      <thead>
        <tr>
          <th>日期</th>
          <th class="num">总量(g)</th>
        </tr>
      </thead>

      <tbody>
        <tr
          v-for="item in items"
          :key="item.date"
        >
          <td>{{ item.date }}</td>
          <td class="num">
            <b>{{ item.total_protein }}</b> g
          </td>
        </tr>
      </tbody>
    </table>
  </section>
</template>

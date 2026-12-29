
<script setup>
import { onMounted, onBeforeUnmount, ref } from 'vue'
import * as echarts from 'echarts'
import {statsApi}from "../api"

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
  const hasData = totals.some(value => value > 0)

  chartInstance.setOption({
  title: {
  show: !hasData,
  text: '最近 7 天暂无蛋白质摄入记录',
  left: 'center',
  top: 'middle',
  textStyle: {
    color: '#999',
    fontSize: 14,
    fontWeight: 'normal'
  }
},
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

// 页面加载后，从后端获取真实统计数据
onMounted(async () => {
  try {
    const data = await statsApi.weekly()

    items.value = data.items || []
    goal.value = data.goal ?? 60

    // 绘制真实数据图表
    drawChart()
  } catch (e) {
    console.error('历史统计加载失败：', e)
    error.value = '历史统计数据加载失败，请检查后端服务是否正常运行。'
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

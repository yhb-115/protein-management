<script setup>
// 进度条组件：父组件（TodayView）把 total / goal / percent 传进来，这里只负责显示
import { computed } from 'vue'

const props = defineProps({
  total: { type: Number, default: 0 },
  goal: { type: Number, default: 60 },
  percent: { type: Number, default: 0 }
})

// 进度条最多铺满 100%
const width = computed(() => Math.min(props.percent, 100))
// 还差多少克达标（最少是 0）
const remain = computed(() => Math.max(props.goal - props.total, 0))
</script>

<template>
  <div>
    <div class="progress-head">
      <span>今日已摄入 <b>{{ total.toFixed(1) }}</b> g / 目标 {{ goal }} g</span>
      <span class="muted">{{ Math.round(percent) }}%</span>
    </div>
    <div class="progress-track">
      <div class="progress-fill" :class="{ done: percent >= 100 }" :style="{ width: width + '%' }"></div>
    </div>
    <p v-if="percent >= 100" class="progress-tip ok">🎉 今日目标已达成！</p>
    <p v-else class="progress-tip">还差 {{ remain.toFixed(1) }} g 达标，继续加油</p>
  </div>
</template>
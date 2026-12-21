<script setup>
// 食物选择下拉框：把 51 种食物按分类分组显示
// v-model：父组件用 <FoodPicker v-model="selectedFoodId" /> 就能双向绑定选中的食物 id
import { computed } from 'vue'

const props = defineProps({
  foods: { type: Array, default: () => [] }
})

const model = defineModel({ default: null })

// 把一维的食物列表整理成 { 分类名: [食物, 食物...] }，方便用 optgroup 分组
const grouped = computed(() => {
  const map = {}
  for (const f of props.foods) {
    if (!map[f.category]) map[f.category] = []
    map[f.category].push(f)
  }
  return map
})
</script>

<template>
  <select v-model="model" class="input">
    <option :value="null" disabled>请选择食物</option>
    <optgroup v-for="(list, cat) in grouped" :key="cat" :label="cat">
      <option v-for="f in list" :key="f.id" :value="f.id">
        {{ f.name }}（每 100g 含 {{ f.protein_per_100g }}g）
      </option>
    </optgroup>
  </select>
</template>
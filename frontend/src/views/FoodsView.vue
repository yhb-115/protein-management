<script setup>
// 食物库页（叶浩彬，Issue #6）：顶部搜索框 + 分类下拉 + 下方表格
// 数据来自 foodApi.list(keyword, category)：
//   { total, items: [{ id, name, category, protein_per_100g }], categories: [...] }
import { onMounted, ref } from 'vue'
import { foodApi } from '../api'

const keyword = ref('')
const category = ref('')
const foods = ref([])
const categories = ref([])
const loading = ref(true)
const error = ref('')

async function loadFoods() {
  loading.value = true
  error.value = ''
  try {
    const data = await foodApi.list(keyword.value, category.value)
    foods.value = data.items
    categories.value = data.categories
  } catch (e) {
    error.value = e.message
  } finally {
    loading.value = false
  }
}

onMounted(() => loadFoods())
</script>

<template>
  <section class="card">
    <h2>食物库</h2>

    <form class="add-row" style="margin-bottom: 16px" @submit.prevent="loadFoods">
      <label class="field grow" style="margin: 0">
        <span>按名称搜索</span>
        <input v-model="keyword" class="input" placeholder="输入食物名称，例如：羊肉" />
      </label>
      <label class="field" style="margin: 0; width: 190px">
        <span>按分类筛选</span>
        <select v-model="category" class="input">
          <option value="">全部分类</option>
          <option v-for="c in categories" :key="c" :value="c">{{ c }}</option>
        </select>
      </label>
      <button class="btn" type="submit" :disabled="loading">
        {{ loading ? '加载中…' : '搜索' }}
      </button>
    </form>

    <div v-if="error" class="error-box">{{ error }}</div>
    <p v-if="loading" class="muted">加载中…</p>
    <template v-else-if="!error">
      <p v-if="foods.length === 0" class="empty">没有找到相关食物，换个关键词或分类试试</p>
      <template v-else>
        <table class="list">
          <thead>
            <tr>
              <th>名称</th>
              <th>分类</th>
              <th class="num">每 100g 蛋白质(g)</th>
            </tr>
          </thead>
          <tbody>
            <tr v-for="f in foods" :key="f.id">
              <td>{{ f.name }}</td>
              <td class="muted">{{ f.category }}</td>
              <td class="num"><b>{{ f.protein_per_100g }}</b> g</td>
            </tr>
          </tbody>
        </table>
        <p class="muted" style="margin: 12px 0 0">共 {{ foods.length }} 种食物</p>
      </template>
    </template>
  </section>
</template>
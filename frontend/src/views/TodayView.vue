<script setup>
// 今日记录页（核心页面，组长 A 已写好）
// 做的事情：显示进度条 → 选食物 + 填克数 → 点添加 → 下面列表多一条 → 可以删除
import { computed, onMounted, ref, watch } from 'vue'
import { foodApi, intakeApi } from '../api'
import ProgressBar from '../components/ProgressBar.vue'
import FoodPicker from '../components/FoodPicker.vue'
import IntakeList from '../components/IntakeList.vue'

// ---- 页面数据 ----
const loading = ref(true)
const error = ref('')
const removeError = ref('')
const items = ref([])
const total = ref(0)
const goal = ref(60)
const percent = ref(0)
const date = ref('')

// ---- 添加表单 ----
const foods = ref([])
const foodsError = ref('')
const selectedFoodId = ref(null)
const weight = ref('')
const submitting = ref(false)
const formMessage = ref('')
const formError = ref('')

// 用户改了选择或克数，就把上一条错误提示清掉，避免旧红字和当前输入矛盾
watch([selectedFoodId, weight], () => {
  if (formError.value) formError.value = ''
})

// 当前选中的食物对象（用来算预览的蛋白质）
const selectedFood = computed(() => foods.value.find((f) => f.id === selectedFoodId.value) || null)

// 输入克数后，实时算一下大约含多少蛋白质
const preview = computed(() => {
  const w = Number(weight.value)
  if (!selectedFood.value || !w || w <= 0) return ''
  return `约含蛋白质 ${((w * selectedFood.value.protein_per_100g) / 100).toFixed(1)} g`
})

async function loadToday() {
  loading.value = true
  error.value = ''
  try {
    const data = await intakeApi.listByDate() // 不传日期 = 今天
    items.value = data.items
    total.value = data.total_protein
    goal.value = data.daily_goal
    percent.value = data.percent
    date.value = data.date
  } catch (e) {
    error.value = e.message
  } finally {
    loading.value = false
  }
}

async function loadFoods() {
  foodsError.value = ''
  try {
    const data = await foodApi.list()
    foods.value = data.items
  } catch (e) {
    foodsError.value = e.message
  }
}

async function handleAdd() {
  formError.value = ''
  formMessage.value = ''

  const w = Number(weight.value)
  if (!selectedFoodId.value) {
    formError.value = '请先选一种食物'
    return
  }
  if (!w || w <= 0) {
    formError.value = '克数要填一个大于 0 的数字'
    return
  }

  submitting.value = true
  try {
    const data = await intakeApi.add(selectedFoodId.value, w)
    formMessage.value = `已添加：${data.food_name} ${data.weight}g，含蛋白质 ${Number(data.protein).toFixed(1)}g`
    weight.value = ''
    await loadToday() // 重新加载今日数据，进度条和列表一起刷新
  } catch (e) {
    formError.value = e.message
  } finally {
    submitting.value = false
  }
}

async function handleRemove(id) {
  removeError.value = ''
  try {
    await intakeApi.remove(id)
    await loadToday()
  } catch (e) {
    removeError.value = e.message
  }
}

// 页面打开时，同时加载今日记录和食物列表
onMounted(async () => {
  await Promise.all([loadToday(), loadFoods()])
})
</script>

<template>
  <section class="card">
    <h2>今日记录 <span v-if="date" class="muted">（{{ date }}）</span></h2>
    <div v-if="error" class="error-box">{{ error }}</div>
    <p v-if="loading" class="muted">加载中…</p>
    <ProgressBar v-else-if="!error" :total="total" :goal="goal" :percent="percent" />
  </section>

  <section class="card">
    <h2>添加食物</h2>
    <div v-if="formError" class="error-box">{{ formError }}</div>
    <div v-if="formMessage" class="ok-box">{{ formMessage }}</div>
    <div v-if="foodsError" class="error-box">食物列表没加载出来：{{ foodsError }}</div>

    <form class="add-row" @submit.prevent="handleAdd" novalidate>
      <label class="field grow" style="margin: 0">
        <span>选择食物</span>
        <FoodPicker :foods="foods" v-model="selectedFoodId" />
      </label>
      <label class="field weight" style="margin: 0">
        <span>吃了多少克</span>
        <input v-model="weight" class="input" type="number" min="1" step="1" placeholder="例如 200" />
      </label>
      <button class="btn" type="submit" :disabled="submitting">
        {{ submitting ? '添加中…' : '添加' }}
      </button>
    </form>
    <p v-if="preview" class="muted" style="margin: 10px 0 0">{{ preview }}</p>
  </section>

  <section class="card">
    <h2>今天吃了什么</h2>
    <div v-if="removeError" class="error-box">{{ removeError }}</div>
    <p v-if="loading" class="muted">加载中…</p>
    <p v-else-if="error" class="muted">加载失败，请稍后刷新重试</p>
    <IntakeList v-else :items="items" @remove="handleRemove" />
  </section>
</template>
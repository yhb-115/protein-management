<script setup>
// 今日饮食记录列表：显示吃过的食物，点"删除"时通知父组件（emit）
defineProps({
  items: { type: Array, default: () => [] }
})

defineEmits(['remove'])
</script>

<template>
  <p v-if="items.length === 0" class="empty">今天还没有记录，在上面选个食物加一条吧</p>

  <table v-else class="list">
    <thead>
      <tr>
        <th>食物</th>
        <th>分类</th>
        <th class="num">重量</th>
        <th class="num">蛋白质</th>
        <th class="num">操作</th>
      </tr>
    </thead>
    <tbody>
      <tr v-for="item in items" :key="item.id">
        <td>{{ item.food_name }}</td>
        <td class="muted">{{ item.category }}</td>
        <td class="num">{{ item.weight }} g</td>
        <td class="num"><b>{{ item.protein }}</b> g</td>
        <td class="num">
          <button class="btn-danger" @click="$emit('remove', item.id)">删除</button>
        </td>
      </tr>
    </tbody>
  </table>
</template>
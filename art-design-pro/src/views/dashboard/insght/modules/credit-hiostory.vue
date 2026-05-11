<template>
  <div class="art-card p-5 mb-5 h-105 max-sm:mb-4">
    <div class="pb-3.5 flex items-center justify-between">
      <span class="text-base font-medium">评分历史趋势</span>
      <span class="px-3 py-1.5 text-[14px] text-gray-600 bg-gray-100 rounded-full">近12月</span>
    </div>

    <LineChartCard
      class="mb-5 max-sm:mb-4"
      :height="16.5"
      :chartData="[790, 810, 800, 830, 850, 860, 870, 870, 870, 871, 871, 872]"
      :lableData="[
        '25/03',
        '25/04',
        '25/05',
        '25/06',
        '25/07',
        '25/08',
        '25/09',
        '25/10',
        '25/11',
        '25/12',
        '26/01'
      ]"
      :showAreaColor="true"
    />

    <div class="flex justify-between mt-5 text-[14px] text-gray-600">
      <div class="font-semibold text-gray-800">起始分 (25/03): 790</div>
      <div class="font-semibold text-green-600">增长: +10.4%</div>
      <div class="font-semibold text-gray-800">最高分: 872</div>
    </div>
  </div>
</template>

<script setup lang="ts">
  import { onMounted } from 'vue'

  defineOptions({ name: 'ScoreChart' })

  onMounted(() => {})
</script>

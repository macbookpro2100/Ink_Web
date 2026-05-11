<template>
  <div class="art-card p-5 mb-5 h-105 max-sm:mb-4">
    <!-- 第一行：头像 + 基础信息 + 标签 -->
    <div class="flex justify-between items-center mb-6">
      <!-- 左侧：头像和姓名 -->
      <div class="flex items-center">
        <!-- 头像 -->
        <div
          class="w-16 h-16 bg-green-500 rounded-full flex items-center justify-center text-white text-xl font-bold mr-4"
        >
          ZH
        </div>
        <!-- 姓名和编号 -->
        <div>
          <div class="text-lg font-bold text-gray-800">张*华</div>
          <div class="text-sm text-gray-500">ZH8821</div>
        </div>
      </div>

      <!-- 右侧：标签 -->
      <div class="bg-green-100 text-green-800 text-xs font-semibold px-3 py-1 rounded-full">
        黄金财富权益会员
      </div>
    </div>

    <!-- 第二行：综合XX分 + 数值 -->
    <div class="flex justify-between items-center">
      <!-- 左侧：标题 -->
      <div>
        <div class="text-lg font-bold text-gray-800">综合XX分</div>
        <div class="text-sm text-gray-500">XXX Credit Insight</div>
      </div>

      <!-- 右侧：数值和状态标签 -->
      <div class="text-right">
        <div class="text-3xl font-bold text-green-600">872</div>
        <div class="bg-green-500 text-white text-xs font-semibold px-3 py-1 rounded-full mt-1">
          AAA卓越
        </div>
      </div>
    </div>

    <ArtGaugeChart :data="[872]" :xAxisData="[]" :showAreaColor="true" />
  </div>
</template>

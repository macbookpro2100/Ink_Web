<template>
  <div class="art-card p-5 mb-5 h-105 max-sm:mb-4">
    <div class="pb-3.5">
      <span class="text-base font-medium">XX分维度</span>
    </div>
    <ArtRadarChart
      :indicator="[
        { name: 'XX生态履约历史', max: 100 },
        { name: '负债与还款能力', max: 100 },
        { name: 'XX业务信用历史', max: 100 },
        { name: '身份特质', max: 100 },
        { name: '负面信息', max: 100 },
        { name: 'XX生态行为偏好', max: 100 }
      ]"
      :data="[
        {
          name: '预算分配',
          value: [80, 70, 90, 85, 75, 82]
        },
        {
          name: '实际开销',
          value: [70, 75, 85, 80, 70, 82]
        }
      ]"
    />
    <div class="text-center">
      <p class="text-center text-sm text-gray-500">6个维度XX分</p>
    </div>
  </div>
</template>

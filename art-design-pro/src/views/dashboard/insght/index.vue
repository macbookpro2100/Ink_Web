<!-- insght页面 -->
<template>
  <div class="insght">
    <ElRow :gutter="20">
      <ElCol :sm="12" :md="12" :lg="8">
        <CreditInsight />
      </ElCol>
      <ElCol :sm="12" :md="12" :lg="8">
        <MultiDimension />
      </ElCol>
      <ElCol :sm="12" :md="12" :lg="8">
        <CreditHiostory />
      </ElCol>
    </ElRow>

    <ElRow :gutter="20">
      <ElCol :sm="24" :md="12" :lg="8">
        <HotCommodity />
      </ElCol>
      <ElCol :sm="24" :md="12" :lg="8">
        <HotCommodity />
      </ElCol>
      <ElCol :sm="24" :md="24" :lg="8">
        <HotCommodity />
      </ElCol>
    </ElRow>
  </div>
</template>

<script setup lang="ts">
  import CreditInsight from './modules/credit-insight.vue'
  import MultiDimension from './modules/multi-dimension.vue'
  import HotCommodity from './modules/hot-commodity.vue'

  import CreditHiostory from './modules/credit-hiostory.vue'

  defineOptions({ name: 'Insght' })
</script>

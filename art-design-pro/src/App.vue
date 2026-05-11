<template>
  <ElConfigProvider size="default" :locale="locales[language]" :z-index="3000">
    <RouterView></RouterView>
  </ElConfigProvider>
</template>

<script setup lang="ts">
  import { useUserStore } from './store/modules/user'
  import zh from 'element-plus/es/locale/lang/zh-cn'
  import en from 'element-plus/es/locale/lang/en'
  import { systemUpgrade } from './utils/sys'
  import { toggleTransition } from './utils/ui/animation'
  import { checkStorageCompatibility } from './utils/storage'
  import { initializeTheme } from './hooks/core/useTheme'

  const userStore = useUserStore()
  const { language } = storeToRefs(userStore)

  const locales = {
    zh: zh,
    en: en
  }

  onBeforeMount(() => {
    const testStart = performance.now()
    toggleTransition(true)
    initializeTheme()
    console.log('onBeforeMount', performance.now() - testStart)
  })

  onMounted(() => {
    const testStart = performance.now()
    checkStorageCompatibility()
    toggleTransition(false)
    systemUpgrade()
    console.log('onMounted', performance.now() - testStart)
  })
</script>

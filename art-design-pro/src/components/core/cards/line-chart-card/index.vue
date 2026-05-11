<!-- 折线图卡片 -->
<template>
  <div class="relative overflow-hidden" :style="{ height: `${height}rem` }">
    <div
      ref="chartRef"
      class="absolute bottom-0 left-0 right-0 box-border w-full"
      :class="isMiniChart ? '!absolute !top-5 !right-5 !bottom-auto !left-auto !h-15 !w-4/10' : ''"
      :style="{ height: isMiniChart ? '200px' : `calc(${height}rem - 0rem)` }"
    ></div>
  </div>
</template>

<script setup lang="ts">
  import { graphic, type EChartsOption } from '@/plugins/echarts'
  // import { getCssVar, hexToRgba } from '@/utils/ui'
  import { useChartOps, useChartComponent } from '@/hooks/core/useChart'

  defineOptions({ name: 'LineChartCard' })

  interface Props {
    /** 高度 */
    height?: number
    /** 颜色 */
    color?: string
    /** 是否显示区域颜色 */
    showAreaColor?: boolean
    /** 图表数据 */
    chartData: number[]

    lableData: string[]
    /** 是否为迷你图表 */
    isMiniChart?: boolean
  }

  const props = withDefaults(defineProps<Props>(), {
    height: 11
  })

  // 使用新的图表组件抽象
  const { chartRef } = useChartComponent({
    props: {
      height: `${props.height}rem`,
      loading: false,
      isEmpty: !props.chartData?.length || props.chartData.every((val) => val === 0)
    },
    checkEmpty: () => !props.chartData?.length || props.chartData.every((val) => val === 0),
    watchSources: [() => props.chartData, () => props.color, () => props.showAreaColor],
    generateOptions: (): EChartsOption => {
      const computedColor = props.color || useChartOps().themeColor

      return {
        grid: {
          top: '1%',
          left: '0%',
          right: '0%',
          bottom: '15%',
          containLabel: true
        },
        legend: {
          data: ['评分'],
          bottom: 10,
          textStyle: {
            color: '#666'
          }
        },
        // xAxis: {
        //   type: 'category',
        //   show: false,
        //   boundaryGap: false
        // },
        xAxis: {
          type: 'category',
          boundaryGap: false,
          data: props.lableData,
          axisLine: {
            lineStyle: {
              color: '#ccc'
            }
          }
        },

        yAxis: {
          type: 'value',
          min: 0,
          max: 1000,
          interval: 200,
          axisLine: {
            lineStyle: {
              color: '#ccc'
            }
          }
        },
        tooltip: {
          trigger: 'axis',
          formatter: (params: any) => {
            const p = params[0]
            return `时间: ${p.name}<br/>数值: ${p.value}`
          }
        },
        // tooltip: props.showTooltip ? getTooltipStyle('item') : undefined,
        axisLabel: {
          color: '#666'
        },
        splitLine: {
          lineStyle: {
            type: 'dashed',
            color: '#eee'
          }
        },
        series: [
          {
            name: '评分',
            type: 'line',
            smooth: true,
            data: props.chartData,
            itemStyle: {
              color: '#4CAF50',
              borderColor: '#4CAF50',
              borderWidth: 2,
              shadowColor: 'rgba(76, 175, 80, 0.3)',
              shadowBlur: 5
            },
            lineStyle: {
              color: '#4CAF50',
              width: 3,
              shadowColor: 'rgba(76, 175, 80, 0.3)',
              shadowBlur: 5
            },
            areaStyle: {
              color: new graphic.LinearGradient(0, 0, 0, 1, [
                { offset: 0, color: 'rgba(76, 175, 80, 0.2)' },
                { offset: 1, color: 'rgba(76, 175, 80, 0)' }
              ])
            }
          }
        ]
      }
    }
  })
</script>

<!-- 商品管理页面 -->
<!-- art-full-height 自动计算出页面剩余高度 -->
<!-- art-table-card 一个符合系统样式的 class，同时自动撑满剩余高度 -->
<!-- 更多 useTable 使用示例请移步至 功能示例 下面的高级表格示例或者查看官方文档 -->
<!-- useTable 文档：https://www.artd.pro/docs/zh/guide/hooks/use-table.html -->
<template>
  <div class="product-page art-full-height">
    <!-- 搜索栏 -->
    <ProductSearch v-model="searchForm" @search="handleSearch" @reset="resetSearchParams" />

    <ElCard class="art-table-card" shadow="never">
      <!-- 表格头部 -->
      <ArtTableHeader v-model:columns="columnChecks" :loading="loading" @refresh="refreshData">
        <template #left>
          <ElSpace wrap>
            <ElButton @click="showDialog('add')" v-ripple>新增商品</ElButton>
            <ElButton
              v-if="selectedRows.length > 0"
              @click="handleBatchDelete"
              type="danger"
              v-ripple
            >
              批量删除({{ selectedRows.length }})
            </ElButton>
          </ElSpace>
        </template>
      </ArtTableHeader>

      <!-- 表格 -->
      <ArtTable
        :loading="loading"
        :data="data"
        :columns="columns"
        :pagination="pagination"
        @selection-change="handleSelectionChange"
        @pagination:size-change="handleSizeChange"
        @pagination:current-change="handleCurrentChange"
        @row-dblclick="handleRowDblClick"
      >
      </ArtTable>

      <!-- 商品弹窗 -->
      <ProductDialog
        v-model:visible="dialogVisible"
        :type="dialogType"
        :product-data="currentProductData"
        @submit="handleDialogSubmit"
      />
    </ElCard>
  </div>
</template>

<script setup lang="ts">
  import ArtButtonTable from '@/components/core/forms/art-button-table/index.vue'
  import { useTable } from '@/hooks/core/useTable'
  import { fetchGetProductList, fetchDeleteProduct } from '@/api/system-manage'
  import ProductSearch from './modules/product-search.vue'
  import ProductDialog from './modules/product-dialog.vue'
  import { ElMessage, ElMessageBox } from 'element-plus'
  import { DialogType } from '@/types'

  defineOptions({ name: 'Product' })

  type ProductListItem = Api.SystemManage.ProductListItem

  // 弹窗相关
  const dialogType = ref<DialogType>('add')
  const dialogVisible = ref(false)
  const currentProductData = ref<Partial<ProductListItem>>({})

  // 选中行
  const selectedRows = ref<ProductListItem[]>([])

  // 搜索表单
  const searchForm = ref({
    name: undefined,
    code: undefined,
    category: undefined,
    status: undefined,
    create_atRange: undefined
  })

  const {
    columns,
    columnChecks,
    data,
    loading,
    pagination,
    getData,
    searchParams,
    resetSearchParams,
    handleSizeChange,
    handleCurrentChange,
    refreshData
  } = useTable({
    // 核心配置
    core: {
      apiFn: fetchGetProductList,
      apiParams: {
        current: 1,
        size: 20,
        ...searchForm.value
      },
      columnsFactory: () => [
        { type: 'selection' }, // 勾选列
        { type: 'index', width: 60, label: '序号' }, // 序号
        {
          prop: 'name',
          label: '商品名称',
          width: 200,
          formatter: (row) => {
            return h('div', { class: 'product-name flex-c' }, [
              h('div', { class: 'product-info' }, [
                h('p', { class: 'name' }, row.name),
                h('p', { class: 'code' }, row.code)
              ])
            ])
          }
        },
        {
          prop: 'category',
          label: '分类',
          width: 100,
          formatter: (row) => {
            const categoryMap: Record<string, string> = {
              electronics: '电子产品',
              clothing: '服装',
              food: '食品',
              books: '图书'
            }
            return h('span', {}, categoryMap[row.category] || row.category)
          }
        },
        {
          prop: 'price',
          label: '价格',
          width: 100,
          formatter: (row) => {
            return h('span', { class: 'price' }, `¥${Number(row.price).toFixed(2)}`)
          }
        },
        {
          prop: 'stock',
          label: '库存',
          width: 80
        },
        {
          prop: 'is_active',
          label: '状态',
          width: 80,
          formatter: (row: Record<string, any>) => {
            const statusConfig = row.is_active === 1
              ? { type: 'success', text: '上架' }
              : { type: 'warning', text: '下架' }
            return h('ElTag', { type: statusConfig.type }, () => statusConfig.text)
          }
        },
        {
          prop: 'created_at',
          label: '创建时间',
          width: 180,
          sortable: true
        },
        {
          prop: 'operation',
          label: '操作',
          width: 120,
          fixed: 'right', // 固定列
          formatter: (row) =>
            h('div', [
              h(ArtButtonTable, {
                type: 'edit',
                onClick: () => showDialog('edit', row)
              }),
              h(ArtButtonTable, {
                type: 'delete',
                onClick: () => deleteProduct(row)
              })
            ])
        }
      ]
    },
    // 数据转换器，用于映射后端返回的字段
    transform: {
      dataTransformer: (data) => {
        if (!Array.isArray(data)) return data
        return data.map((item) => ({
          ...item
        }))
      }
    }
  })

  /**
   * 搜索处理
   * @param params 参数
   */
  const handleSearch = (params: Record<string, any>) => {
    // 处理时间范围参数
    const { create_atRange, ...filtersParams } = params
    const [startTime, endTime] = Array.isArray(create_atRange) ? create_atRange : [null, null]

    // 搜索参数赋值
    Object.assign(searchParams, { ...filtersParams, startTime, endTime })
    getData()
  }

  /**
   * 显示商品弹窗
   */
  const showDialog = (type: DialogType, row?: ProductListItem): void => {
    dialogType.value = type
    currentProductData.value = row || {}
    nextTick(() => {
      dialogVisible.value = true
    })
  }

  /**
   * 双击行查看详情
   */
  const handleRowDblClick = (row: ProductListItem): void => {
    showDialog('edit', row)
  }

  /**
   * 删除商品
   */
  const deleteProduct = async (row: ProductListItem): Promise<void> => {
    try {
      await ElMessageBox.confirm(`确定删除商品"${row.name}"吗？`, '删除确认', {
        confirmButtonText: '确定',
        cancelButtonText: '取消',
        type: 'warning'
      })
      await fetchDeleteProduct(row.id)
      ElMessage.success('删除成功')
      refreshData()
    } catch (error) {
      if (error !== 'cancel') {
        console.error('删除失败:', error)
        ElMessage.error('删除失败，请重试')
      } else {
        ElMessage.info('已取消删除')
      }
    }
  }

  /**
   * 批量删除
   */
  const handleBatchDelete = async (): Promise<void> => {
    if (selectedRows.value.length === 0) return

    try {
      await ElMessageBox.confirm(`确定批量删除${selectedRows.value.length}个商品吗？`, '批量删除确认', {
        confirmButtonText: '确定',
        cancelButtonText: '取消',
        type: 'warning'
      })

      // 批量删除（逐个删除，也可以改为后端批量删除接口）
      const promises = selectedRows.value.map(row => fetchDeleteProduct(row.id))
      await Promise.all(promises)
      
      ElMessage.success('批量删除成功')
      refreshData()
    } catch (error) {
      if (error !== 'cancel') {
        console.error('批量删除失败:', error)
        ElMessage.error('批量删除失败，请重试')
      } else {
        ElMessage.info('已取消删除')
      }
    }
  }

  /**
   * 处理弹窗提交事件
   */
  const handleDialogSubmit = async () => {
    try {
      dialogVisible.value = false
      currentProductData.value = {}
      refreshData()
    } catch (error) {
      console.error('提交失败:', error)
      ElMessage.error('提交失败，请重试')
    }
  }

  /**
   * 处理表格行选择变化
   */
  const handleSelectionChange = (selection: ProductListItem[]): void => {
    selectedRows.value = selection
    console.log('选中行数据:', selectedRows.value)
  }

  onMounted(() => {
    console.log('onMounted')
  })
</script>

<style lang="scss" scoped>
  .product-page {
    .product-name {
      .product-info {
        .name {
          font-weight: 500;
          color: var(--el-text-color-primary);
        }

        .code {
          font-size: 12px;
          color: var(--el-text-color-secondary);
          margin-top: 4px;
        }
      }
    }

    .price {
      color: var(--el-color-primary);
      font-weight: 500;
    }
  }
</style>

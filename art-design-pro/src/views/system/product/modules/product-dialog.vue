<template>
  <ElDialog
    v-model="dialogVisible"
    :title="dialogType === 'add' ? '添加商品' : '编辑商品'"
    width="40%"
    align-center
  >
    <ElForm ref="formRef" :model="formData" :rules="rules" label-width="100px">
      <ElRow :gutter="20">
        <ElCol :xs="24" :sm="12">
          <ElFormItem label="商品名称" prop="name">
            <ElInput v-model="formData.name" placeholder="请输入商品名称" />
          </ElFormItem>
        </ElCol>
        <ElCol :xs="24" :sm="12">
          <ElFormItem label="商品编码" prop="code">
            <ElInput v-model="formData.code" placeholder="请输入商品编码" />
          </ElFormItem>
        </ElCol>
      </ElRow>
      <ElRow :gutter="20">
        <ElCol :xs="24" :sm="12">
          <ElFormItem label="分类" prop="category">
            <ElSelect v-model="formData.category" placeholder="请选择分类">
              <ElOption label="电子产品" value="electronics" />
              <ElOption label="服装" value="clothing" />
              <ElOption label="食品" value="food" />
              <ElOption label="图书" value="books" />
            </ElSelect>
          </ElFormItem>
        </ElCol>
        <ElCol :xs="24" :sm="12">
          <ElFormItem label="价格" prop="price">
            <ElInputNumber
              v-model="formData.price"
              :min="0"
              :precision="2"
              placeholder="请输入价格"
              style="width: 100%"
            />
          </ElFormItem>
        </ElCol>
      </ElRow>
      <ElRow :gutter="20">
        <ElCol :xs="24" :sm="12">
          <ElFormItem label="库存" prop="stock">
            <ElInputNumber
              v-model="formData.stock"
              :min="0"
              placeholder="请输入库存"
              style="width: 100%"
            />
          </ElFormItem>
        </ElCol>
        <ElCol :xs="24" :sm="12">
          <ElFormItem label="状态" prop="status">
            <ElSelect v-model="formData.status" placeholder="请选择状态">
              <ElOption label="上架" value="1" />
              <ElOption label="下架" value="2" />
            </ElSelect>
          </ElFormItem>
        </ElCol>
      </ElRow>
      <ElFormItem label="商品描述" prop="description">
        <ElInput
          v-model="formData.description"
          type="textarea"
          :rows="4"
          placeholder="请输入商品描述"
        />
      </ElFormItem>
    </ElForm>
    <template #footer>
      <div class="dialog-footer">
        <ElButton @click="dialogVisible = false">取消</ElButton>
        <ElButton type="primary" @click="handleSubmit">提交</ElButton>
      </div>
    </template>
  </ElDialog>
</template>

<script setup lang="ts">
  import type { FormInstance, FormRules } from 'element-plus'
  import { fetchCreateProduct, fetchUpdateProduct } from '@/api/system-manage'

  interface Props {
    visible: boolean
    type: string
    productData?: Partial<Api.SystemManage.ProductListItem>
  }

  interface Emits {
    (e: 'update:visible', value: boolean): void
    (e: 'submit'): void
  }

  const props = defineProps<Props>()
  const emit = defineEmits<Emits>()

  // 对话框显示控制
  const dialogVisible = computed({
    get: () => props.visible,
    set: (value) => emit('update:visible', value)
  })

  const dialogType = computed(() => props.type)

  // 表单实例
  const formRef = ref<FormInstance>()

  // 表单数据
  const formData = reactive({
    name: '',
    code: '',
    category: undefined as string | undefined,
    price: 0,
    stock: 0,
    status: '1',
    description: ''
  })

  // 表单验证规则
  const rules: FormRules = {
    name: [
      { required: true, message: '请输入商品名称', trigger: 'blur' },
      { min: 2, max: 50, message: '长度在 2 到 50 个字符', trigger: 'blur' }
    ],
    code: [
      { required: true, message: '请输入商品编码', trigger: 'blur' },
      { min: 2, max: 20, message: '长度在 2 到 20 个字符', trigger: 'blur' }
    ],
    category: [{ required: true, message: '请选择分类', trigger: 'change' }],
    price: [{ required: true, message: '请输入价格', trigger: 'change' }],
    stock: [{ required: true, message: '请输入库存', trigger: 'change' }],
    status: [{ required: true, message: '请选择状态', trigger: 'change' }]
  }

  /**
   * 初始化表单数据
   * 根据对话框类型（新增/编辑）填充表单
   */
  const initFormData = () => {
    const isEdit = props.type === 'edit' && props.productData
    const row = props.productData

    Object.assign(formData, {
      name: isEdit && row ? row.name || '' : '',
      code: isEdit && row ? row.code || '' : '',
      category: isEdit && row ? row.category || undefined : undefined,
      price: isEdit && row ? (row.price ? Number(row.price) : 0) : 0,
      stock: isEdit && row ? (row.stock ? Number(row.stock) : 0) : 0,
      is_active: isEdit && row ? (row.is_active !== undefined ? row.is_active : 1) : 1,
      description: isEdit && row ? row.description || '' : ''
    })
  }

  /**
   * 监听对话框状态变化
   * 当对话框打开时初始化表单数据并清除验证状态
   */
  watch(
    () => [props.visible, props.type, props.productData],
    ([visible]) => {
      if (visible) {
        initFormData()
        nextTick(() => {
          formRef.value?.clearValidate()
        })
      }
    },
    { immediate: true }
  )

  /**
   * 提交表单
   * 验证通过后调用创建/更新 API
   */
  const handleSubmit = async () => {
    if (!formRef.value) return

    await formRef.value.validate(async (valid) => {
      if (valid) {
        try {
          // 将 status 转换为 is_active (1=上架, 2=下架 -> 1=启用, 0=禁用)
          const is_active = formData.status === '1' ? 1 : 0
          
          const params = {
            code: formData.code,
            name: formData.name,
            description: formData.description,
            price: formData.price,
            stock: formData.stock,
            category: formData.category,
            is_active
          }

          if (dialogType.value === 'add') {
            // 新增商品
            await fetchCreateProduct(params)
            ElMessage.success('添加成功')
          } else {
            // 编辑商品
            const productId = props.productData?.id
            if (productId) {
              await fetchUpdateProduct(productId, params)
              ElMessage.success('更新成功')
            }
          }

          dialogVisible.value = false
          emit('submit')
        } catch (error) {
          console.error('提交失败:', error)
          ElMessage.error('提交失败，请重试')
        }
      }
    })
  }
</script>

import request from '@/utils/http'
import { AppRouteRecord } from '@/types/router'
import { PRODUCT_LIST_DATA, paginateData } from '@/mock/temp/productList'

// 获取用户列表
export function fetchGetUserList(params: Api.SystemManage.UserSearchParams) {
  return request.get<Api.SystemManage.UserList>({
    url: '/api/user/list',
    params
  })
}

// 获取角色列表
export function fetchGetRoleList(params: Api.SystemManage.RoleSearchParams) {
  return request.get<Api.SystemManage.RoleList>({
    url: '/api/role/list',
    params
  })
}

// 获取商品列表
export function fetchGetProductList(params: Api.SystemManage.ProductSearchParams) {
  return request.get<Api.SystemManage.ProductList>({
    url: '/api/products',
    params
  })
}

// 创建商品
export function fetchCreateProduct(data: Api.SystemManage.ProductParams) {
  return request.post<Api.SystemManage.Product>({
    url: '/api/products',
    data
  })
}

// 更新商品
export function fetchUpdateProduct(id: number, data: Api.SystemManage.ProductParams) {
  return request.put<Api.SystemManage.Product>({
    url: `/api/products/${id}`,
    data
  })
}

// 删除商品
export function fetchDeleteProduct(id: number) {
  return request.del({
    url: `/api/products/${id}`
  })
}

// 获取菜单列表
export function fetchGetMenuList() {
  return request.get<AppRouteRecord[]>({
    url: '/api/v3/system/menus'
  })
}

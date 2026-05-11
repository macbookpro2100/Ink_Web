import request from '@/utils/http'
import { ApiStatus } from '@/utils/http/status'

/**
 * 登录
 * @param params 登录参数
 * @returns 登录响应
 */
export function fetchLogin(params: Api.Auth.LoginParams) {
  return request.post<Api.Auth.LoginResponse>({
    url: '/api/auth/login',
    params
    // showSuccessMessage: true // 显示成功消息
    // showErrorMessage: false // 不显示错误消息
  })
}

/**
 * 注册
 * @param params 注册参数
 * @returns 注册响应
 */
export function fetchRegister(params: Api.Auth.RegisterParams) {
  return request.post<Api.Common.Response>({
    url: '/api/auth/register',
    params
  })
}

/**
 * 获取用户信息
 * @returns 用户信息
 */
export function fetchGetUserInfo() {
  return request.get<Api.Auth.UserInfo>({
    url: '/api/user/info'
    // 自定义请求头
    // headers: {
    //   'X-Custom-Header': 'your-custom-value'
    // }
  })
}

// import loginfo from '@/mock/json/login.json'
// import userInfo from '@/mock/json/info.json'

// export function sleep(time: number) {
//   return new Promise((resolve) => {
//     setTimeout(() => {
//       resolve(`sleep ${time} ms`)
//     }, time)
//   })
// }

// export function fetchLogin(params: Api.Auth.LoginParams) {
//   sleep(0)
//   return loginfo.data
//   // return request.post<Api.Auth.LoginResponse>({
//   //   url: '/api/auth/login',
//   //   params
//   //   // showSuccessMessage: true // 显示成功消息
//   //   // showErrorMessage: false // 不显示错误消息
//   // })\n// }

// /**
//  * 获取用户信息
//  * @returns 用户信息
//  */
// export function fetchGetUserInfo() {
//   sleep(0)
//   return userInfo.data
// }
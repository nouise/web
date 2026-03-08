/**
 * API Client for Yiping Liu Personal Website
 * 基于 Axios 的 API 客户端
 */

import axios from 'axios'
import { ElMessage } from 'element-plus'

// API 基础配置
const API_BASE_URL = import.meta.env.VITE_API_URL || '/api'

// 创建 axios 实例
const apiClient = axios.create({
  baseURL: API_BASE_URL,
  timeout: 10000,
  headers: {
    'Content-Type': 'application/json',
  },
})

// 请求拦截器 - 添加 token
apiClient.interceptors.request.use(
  (config) => {
    const token = localStorage.getItem('token')
    if (token) {
      config.headers.Authorization = `Bearer ${token}`
    }
    return config
  },
  (error) => {
    return Promise.reject(error)
  }
)

// 响应拦截器 - 统一处理响应
apiClient.interceptors.response.use(
  (response) => {
    // 后端返回的数据格式: { code, message, data }
    const { data } = response

    // 如果是文件下载或二进制数据，直接返回
    if (response.config.responseType === 'blob') {
      return response
    }

    // 处理后端统一的响应格式
    if (data && typeof data === 'object') {
      // 成功响应
      if (data.code === 200 || data.code === 201) {
        return data.data !== undefined ? data.data : data
      }

      // 错误响应
      if (data.code && data.code !== 200) {
        const errorMsg = data.message || '请求失败'
        ElMessage.error(errorMsg)
        return Promise.reject(new Error(errorMsg))
      }
    }

    return data
  },
  (error) => {
    // 处理 HTTP 错误
    if (error.response) {
      const { status, data } = error.response

      switch (status) {
        case 401:
          ElMessage.error('登录已过期，请重新登录')
          localStorage.removeItem('token')
          localStorage.removeItem('user')
          window.location.href = '/login'
          break
        case 403:
          ElMessage.error('没有权限执行此操作')
          break
        case 404:
          ElMessage.error(data?.message || '请求的资源不存在')
          break
        case 422:
          ElMessage.error(data?.message || '请求参数错误')
          break
        case 500:
          ElMessage.error('服务器内部错误，请稍后重试')
          break
        default:
          ElMessage.error(data?.message || `请求失败 (${status})`)
      }
    } else if (error.request) {
      ElMessage.error('网络连接失败，请检查网络')
    } else {
      ElMessage.error(error.message || '请求发生错误')
    }

    return Promise.reject(error)
  }
)

// ========== 认证 API ==========
export const authAPI = {
  /**
   * 用户登录
   * @param {string} username - 用户名
   * @param {string} password - 密码
   * @returns {Promise<{access_token: string, token_type: string}>}
   */
  login: async (username, password) => {
    const formData = new URLSearchParams()
    formData.append('username', username)
    formData.append('password', password)

    const response = await apiClient.post('/auth/login', formData, {
      headers: { 'Content-Type': 'application/x-www-form-urlencoded' },
    })

    // 登录接口返回原始格式，需要特殊处理
    if (response.access_token) {
      localStorage.setItem('token', response.access_token)
      return response
    }
    return response
  },

  /**
   * 获取当前用户信息
   * @returns {Promise<User>}
   */
  getMe: () => apiClient.get('/auth/me'),

  /**
   * 修改密码
   * @param {string} oldPassword - 旧密码
   * @param {string} newPassword - 新密码
   * @returns {Promise<{message: string}>}
   */
  changePassword: (oldPassword, newPassword) =>
    apiClient.post('/auth/change-password', null, {
      params: { old_password: oldPassword, new_password: newPassword },
    }),

  /**
   * 退出登录
   */
  logout: () => {
    localStorage.removeItem('token')
    localStorage.removeItem('user')
  },

  /**
   * 检查是否已登录
   * @returns {boolean}
   */
  isAuthenticated: () => !!localStorage.getItem('token'),
}

// ========== 论文 API ==========
export const papersAPI = {
  /**
   * 获取论文列表（分页）
   * @param {Object} params - 查询参数
   * @param {number} params.skip - 跳过的记录数
   * @param {number} params.limit - 每页数量
   * @param {number} params.year - 按年份筛选
   * @param {string} params.venue - 按会议筛选
   * @param {string} params.search - 搜索标题
   * @returns {Promise<PaginatedResponse<Paper>>}
   */
  getList: (params = {}) => apiClient.get('/papers/', { params }),

  /**
   * 获取所有论文（不分页）
   * @returns {Promise<Paper[]>}
   */
  getAll: () => apiClient.get('/papers/all'),

  /**
   * 获取单篇论文
   * @param {number} id - 论文ID
   * @returns {Promise<Paper>}
   */
  getById: (id) => apiClient.get(`/papers/${id}`),

  /**
   * 创建论文（需认证）
   * @param {Object} data - 论文数据
   * @returns {Promise<Paper>}
   */
  create: (data) => apiClient.post('/papers/', data),

  /**
   * 更新论文（需认证）
   * @param {number} id - 论文ID
   * @param {Object} data - 更新的数据
   * @returns {Promise<Paper>}
   */
  update: (id, data) => apiClient.put(`/papers/${id}`, data),

  /**
   * 删除论文（需认证）
   * @param {number} id - 论文ID
   * @returns {Promise<{message: string}>}
   */
  delete: (id) => apiClient.delete(`/papers/${id}`),
}

// ========== 项目 API ==========
export const projectsAPI = {
  /**
   * 获取项目列表（分页）
   * @param {Object} params - 查询参数
   * @returns {Promise<PaginatedResponse<Project>>}
   */
  getList: (params = {}) => apiClient.get('/projects/', { params }),

  /**
   * 获取所有项目
   * @returns {Promise<Project[]>}
   */
  getAll: () => apiClient.get('/projects/all'),

  /**
   * 获取单个项目
   * @param {number} id
   * @returns {Promise<Project>}
   */
  getById: (id) => apiClient.get(`/projects/${id}`),

  /**
   * 创建项目（需认证）
   * @param {Object} data
   * @returns {Promise<Project>}
   */
  create: (data) => apiClient.post('/projects/', data),

  /**
   * 更新项目（需认证）
   * @param {number} id
   * @param {Object} data
   * @returns {Promise<Project>}
   */
  update: (id, data) => apiClient.put(`/projects/${id}`, data),

  /**
   * 删除项目（需认证）
   * @param {number} id
   * @returns {Promise<{message: string}>}
   */
  delete: (id) => apiClient.delete(`/projects/${id}`),
}

// ========== 博客 API ==========
export const blogsAPI = {
  /**
   * 获取博客列表（分页，管理员用）
   * @param {Object} params
   * @returns {Promise<PaginatedResponse<Blog>>}
   */
  getList: (params = {}) => apiClient.get('/blogs/', { params }),

  /**
   * 获取已发布博客（公开）
   * @param {Object} params
   * @returns {Promise<PaginatedResponse<Blog>>}
   */
  getPublished: (params = {}) => apiClient.get('/blogs/published', { params }),

  /**
   * 获取所有博客（不分页）
   * @returns {Promise<Blog[]>}
   */
  getAll: () => apiClient.get('/blogs/all'),

  /**
   * 获取单篇博客
   * @param {number} id
   * @returns {Promise<Blog>}
   */
  getById: (id) => apiClient.get(`/blogs/${id}`),

  /**
   * 创建博客（需认证）
   * @param {Object} data
   * @returns {Promise<Blog>}
   */
  create: (data) => apiClient.post('/blogs/', data),

  /**
   * 更新博客（需认证）
   * @param {number} id
   * @param {Object} data
   * @returns {Promise<Blog>}
   */
  update: (id, data) => apiClient.put(`/blogs/${id}`, data),

  /**
   * 删除博客（需认证）
   * @param {number} id
   * @returns {Promise<{message: string}>}
   */
  delete: (id) => apiClient.delete(`/blogs/${id}`),

  /**
   * 增加浏览量
   * @param {number} id
   * @returns {Promise<{views: number}>}
   */
  incrementView: (id) => apiClient.post(`/blogs/${id}/view`),
}

// ========== 留言 API ==========
export const messagesAPI = {
  /**
   * 获取公开留言列表（无需认证）
   * @param {Object} params
   * @returns {Promise<{items: Message[], total: number}>}
   */
  getPublic: (params = {}) => apiClient.get('/messages/public', { params }),

  /**
   * 获取留言列表（需认证）
   * @param {Object} params
   * @returns {Promise<PaginatedResponse<Message>>}
   */
  getList: (params = {}) => apiClient.get('/messages/', { params }),

  /**
   * 获取留言统计（需认证）
   * @returns {Promise<{total: number, pending: number, replied: number}>}
   */
  getStats: () => apiClient.get('/messages/stats'),

  /**
   * 创建留言（公开）
   * @param {Object} data
   * @returns {Promise<Message>}
   */
  create: (data) => apiClient.post('/messages/', data),

  /**
   * 获取单条留言（需认证）
   * @param {number} id
   * @returns {Promise<Message>}
   */
  getById: (id) => apiClient.get(`/messages/${id}`),

  /**
   * 回复留言（需认证）
   * @param {number} id
   * @param {string} reply
   * @returns {Promise<{message: string}>}
   */
  reply: (id, reply) =>
    apiClient.put(`/messages/${id}/reply`, null, { params: { reply } }),

  /**
   * 删除留言（需认证）
   * @param {number} id
   * @returns {Promise<{message: string}>}
   */
  delete: (id) => apiClient.delete(`/messages/${id}`),
}

// 默认导出
export default apiClient

// 导出所有 API
export const api = {
  auth: authAPI,
  papers: papersAPI,
  projects: projectsAPI,
  blogs: blogsAPI,
  messages: messagesAPI,
}

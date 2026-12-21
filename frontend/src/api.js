// 所有跟后端打交道的代码都集中在这个文件里（用 axios 库）
// 好处：组件里不用关心网址、token，直接调用 authApi.login(...) 这样的函数就行
import axios from 'axios'

const api = axios.create({
  baseURL: '/api', // 开发时由 Vite 转发到 8000 端口；打包后和后端同一个地址
  timeout: 10000
})

// 请求拦截器：每次发请求前，自动把登录时存的 token 放进请求头 Authorization
api.interceptors.request.use((config) => {
  const token = localStorage.getItem('token')
  if (token) {
    config.headers.Authorization = `Bearer ${token}`
  }
  return config
})

// 响应拦截器：成功时直接返回后端给的 JSON 数据；失败时统一整理错误信息
api.interceptors.response.use(
  (res) => res.data,
  (err) => {
    const status = err.response?.status
    if (status === 401 && location.pathname !== '/login') {
      // token 失效：清掉登录信息，跳回登录页
      localStorage.removeItem('token')
      localStorage.removeItem('username')
      location.href = '/login'
    }
    const detail = err.response?.data?.detail
    let message = '网络出错了，请稍后再试'
    if (typeof detail === 'string') message = detail
    else if (Array.isArray(detail)) message = '填写的内容格式不对，请检查一下'
    return Promise.reject(new Error(message))
  }
)

// ---- 认证 ----
export const authApi = {
  register: (username, password) => api.post('/auth/register', { username, password }),
  login: (username, password) => api.post('/auth/login', { username, password }),
  me: () => api.get('/users/me'),
  updateGoal: (dailyGoal) => api.put('/users/me/goal', { daily_goal: dailyGoal })
}

// ---- 食物库 ----
export const foodApi = {
  // 返回 { total, items: [{ id, name, category, protein_per_100g }], categories: [...] }
  list: (keyword = '', category = '') => api.get('/foods', { params: { keyword, category } })
}

// ---- 饮食记录 ----
export const intakeApi = {
  // 返回 { date, items: [{ id, food_name, category, weight, protein, ... }], total_protein, daily_goal, percent }
  listByDate: (date) => api.get('/intake', { params: { date } }),
  add: (foodId, weight, recordDate) => api.post('/intake', { food_id: foodId, weight, record_date: recordDate || null }),
  remove: (id) => api.delete(`/intake/${id}`)
}

// ---- 统计 ----
export const statsApi = {
  // 返回 { items: [{ date, total_protein }] × 7, goal }
  weekly: (end) => api.get('/stats/weekly', { params: { end } })
}

export default api
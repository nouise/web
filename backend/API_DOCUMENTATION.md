# Yiping Liu Personal Website API 文档

## 基本信息

- **Base URL**: `http://localhost:8000/api`
- **API 文档**: `http://localhost:8000/docs` (Swagger UI)
- **认证方式**: Bearer Token (JWT)

## 认证

所有管理接口（创建、更新、删除）都需要认证。公开接口（获取列表、详情）不需要认证。

### 获取 Token

```http
POST /api/auth/login
Content-Type: application/x-www-form-urlencoded

username=admin&password=admin123
```

**响应**:
```json
{
  "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "token_type": "bearer"
}
```

### 使用 Token

在请求头中添加:
```
Authorization: Bearer <your_token>
```

---

## 通用响应格式

### 成功响应 (列表/分页)
```json
{
  "code": 200,
  "message": "success",
  "data": {
    "items": [...],
    "total": 100,
    "page": 1,
    "page_size": 10,
    "total_pages": 10
  }
}
```

### 成功响应 (单个对象)
```json
{
  "code": 200,
  "message": "success",
  "data": { ... }
}
```

### 错误响应
```json
{
  "code": 400,
  "message": "错误信息",
  "data": null
}
```

---

## 论文 API

### 获取论文列表（分页）

```http
GET /api/papers/?skip=0&limit=10&year=2024&search=machine
```

**参数**:
- `skip`: 跳过的记录数 (默认: 0)
- `limit`: 每页数量 (默认: 10, 最大: 100)
- `year`: 按年份筛选 (可选)
- `venue`: 按会议/期刊筛选 (可选)
- `search`: 搜索标题 (可选)

**响应**:
```json
{
  "code": 200,
  "message": "success",
  "data": {
    "items": [
      {
        "id": 1,
        "title": "论文标题",
        "authors": ["作者1", "作者2"],
        "venue": "会议名称",
        "year": 2024,
        "abstract": "摘要内容",
        "thumbnail": "图片URL",
        "project_url": "项目链接",
        "paper_url": "论文链接",
        "code_url": "代码链接",
        "arxiv_url": "ArXiv链接",
        "tags": ["标签1", "标签2"],
        "highlights": ["亮点1", "亮点2"],
        "created_at": "2024-01-01T00:00:00"
      }
    ],
    "total": 10,
    "page": 1,
    "page_size": 10,
    "total_pages": 1
  }
}
```

### 获取所有论文（不分页）

```http
GET /api/papers/all
```

### 获取单篇论文

```http
GET /api/papers/{paper_id}
```

### 创建论文（需认证）

```http
POST /api/papers/
Authorization: Bearer <token>
Content-Type: application/json

{
  "title": "论文标题",
  "authors": ["作者1", "作者2"],
  "venue": "会议名称",
  "year": 2024,
  "abstract": "摘要内容",
  "thumbnail": "图片URL",
  "project_url": "项目链接",
  "paper_url": "论文链接",
  "code_url": "代码链接",
  "arxiv_url": "ArXiv链接",
  "tags": ["标签1"],
  "highlights": ["亮点1"]
}
```

### 更新论文（需认证）

```http
PUT /api/papers/{paper_id}
Authorization: Bearer <token>
Content-Type: application/json

{
  "title": "新标题",
  "year": 2024
}
```

**注意**: 只发送需要更新的字段

### 删除论文（需认证）

```http
DELETE /api/papers/{paper_id}
Authorization: Bearer <token>
```

---

## 项目 API

### 获取项目列表（分页）

```http
GET /api/projects/?skip=0&limit=10&category=AI&status=active
```

**参数**:
- `skip`: 跳过的记录数
- `limit`: 每页数量
- `category`: 按分类筛选
- `status`: 按状态筛选 (active/archived)
- `search`: 搜索标题

**响应**:
```json
{
  "code": 200,
  "message": "success",
  "data": {
    "items": [
      {
        "id": 1,
        "title": "项目名称",
        "description": "项目描述",
        "thumbnail": "图片URL",
        "category": "AI",
        "tech_stack": ["Python", "FastAPI"],
        "features": ["功能1", "功能2"],
        "github_url": "GitHub链接",
        "demo_url": "演示链接",
        "status": "active",
        "tags": ["标签1"],
        "created_at": "2024-01-01T00:00:00"
      }
    ],
    "total": 10,
    "page": 1,
    "page_size": 10,
    "total_pages": 1
  }
}
```

### 获取所有项目（不分页）

```http
GET /api/projects/all
```

### 获取单个项目

```http
GET /api/projects/{project_id}
```

### 创建项目（需认证）

```http
POST /api/projects/
Authorization: Bearer <token>
Content-Type: application/json

{
  "title": "项目名称",
  "description": "项目描述",
  "thumbnail": "图片URL",
  "category": "AI",
  "tech_stack": ["Python", "FastAPI"],
  "features": ["功能1"],
  "github_url": "GitHub链接",
  "demo_url": "演示链接",
  "status": "active",
  "tags": ["标签1"]
}
```

### 更新项目（需认证）

```http
PUT /api/projects/{project_id}
Authorization: Bearer <token>
Content-Type: application/json

{
  "title": "新名称",
  "status": "archived"
}
```

### 删除项目（需认证）

```http
DELETE /api/projects/{project_id}
Authorization: Bearer <token>
```

---

## 博客 API

### 获取博客列表（分页，管理员用）

```http
GET /api/blogs/?skip=0&limit=10&category=tech&status=published
```

**参数**:
- `skip`: 跳过的记录数
- `limit`: 每页数量
- `category`: 按分类筛选
- `status`: 按状态筛选 (draft/published)
- `search`: 搜索标题

### 获取已发布博客（公开接口）

```http
GET /api/blogs/published?skip=0&limit=10&category=tech
```

### 获取所有博客（不分页，管理员用）

```http
GET /api/blogs/all
```

### 获取单篇博客

```http
GET /api/blogs/{blog_id}
```

**响应**:
```json
{
  "id": 1,
  "title": "博客标题",
  "content": "博客内容（支持Markdown）",
  "excerpt": "摘要",
  "category": "tech",
  "tags": ["标签1", "标签2"],
  "thumbnail": "图片URL",
  "read_time": "5 min",
  "views": 100,
  "status": "published",
  "created_at": "2024-01-01T00:00:00",
  "updated_at": "2024-01-02T00:00:00"
}
```

### 创建博客（需认证）

```http
POST /api/blogs/
Authorization: Bearer <token>
Content-Type: application/json

{
  "title": "博客标题",
  "content": "博客内容",
  "excerpt": "摘要",
  "category": "tech",
  "tags": ["标签1"],
  "thumbnail": "图片URL",
  "read_time": "5 min",
  "status": "draft"
}
```

### 更新博客（需认证）

```http
PUT /api/blogs/{blog_id}
Authorization: Bearer <token>
Content-Type: application/json

{
  "title": "新标题",
  "status": "published"
}
```

### 删除博客（需认证）

```http
DELETE /api/blogs/{blog_id}
Authorization: Bearer <token>
```

### 增加浏览量

```http
POST /api/blogs/{blog_id}/view
```

---

## 留言 API

### 获取留言列表（需认证）

```http
GET /api/messages/?skip=0&limit=10&status=pending
Authorization: Bearer <token>
```

**参数**:
- `skip`: 跳过的记录数
- `limit`: 每页数量
- `status`: 按状态筛选 (pending/replied)

**响应**:
```json
{
  "code": 200,
  "message": "success",
  "data": {
    "items": [
      {
        "id": 1,
        "name": "访客姓名",
        "email": "visitor@example.com",
        "content": "留言内容",
        "reply": "回复内容",
        "status": "replied",
        "created_at": "2024-01-01T00:00:00"
      }
    ],
    "total": 10,
    "page": 1,
    "page_size": 10,
    "total_pages": 1
  }
}
```

### 获取留言统计（需认证）

```http
GET /api/messages/stats
Authorization: Bearer <token>
```

**响应**:
```json
{
  "code": 200,
  "message": "success",
  "data": {
    "total": 100,
    "pending": 20,
    "replied": 80
  }
}
```

### 创建留言（公开接口）

```http
POST /api/messages/
Content-Type: application/json

{
  "name": "访客姓名",
  "email": "visitor@example.com",
  "content": "留言内容"
}
```

### 获取单条留言（需认证）

```http
GET /api/messages/{message_id}
Authorization: Bearer <token>
```

### 回复留言（需认证）

```http
PUT /api/messages/{message_id}/reply?reply=回复内容
Authorization: Bearer <token>
```

### 删除留言（需认证）

```http
DELETE /api/messages/{message_id}
Authorization: Bearer <token>
```

---

## 认证 API

### 登录

```http
POST /api/auth/login
Content-Type: application/x-www-form-urlencoded

username=admin&password=admin123
```

**响应**:
```json
{
  "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "token_type": "bearer"
}
```

### 获取当前用户信息（需认证）

```http
GET /api/auth/me
Authorization: Bearer <token>
```

**响应**:
```json
{
  "id": 1,
  "username": "admin",
  "email": "admin@example.com",
  "role": "admin",
  "is_active": true
}
```

### 修改密码（需认证）

```http
POST /api/auth/change-password?old_password=旧密码&new_password=新密码
Authorization: Bearer <token>
```

### 注册（仅初始化用）

```http
POST /api/auth/register
Content-Type: application/json

{
  "username": "newuser",
  "email": "user@example.com",
  "password": "password123"
}
```

---

## 状态码说明

| 状态码 | 说明 |
|--------|------|
| 200 | 请求成功 |
| 201 | 创建成功 |
| 400 | 请求参数错误 |
| 401 | 未认证/认证失败 |
| 404 | 资源不存在 |
| 422 | 请求体验证错误 |
| 500 | 服务器内部错误 |

---

## 前端使用示例

### Axios 配置示例

```javascript
import axios from 'axios';

const api = axios.create({
  baseURL: 'http://localhost:8000/api',
  headers: {
    'Content-Type': 'application/json',
  },
});

// 请求拦截器 - 添加 token
api.interceptors.request.use((config) => {
  const token = localStorage.getItem('token');
  if (token) {
    config.headers.Authorization = `Bearer ${token}`;
  }
  return config;
});

// 响应拦截器 - 统一处理错误
api.interceptors.response.use(
  (response) => response.data,
  (error) => {
    if (error.response?.status === 401) {
      localStorage.removeItem('token');
      window.location.href = '/login';
    }
    return Promise.reject(error);
  }
);

export default api;
```

### API 调用示例

```javascript
import api from './api';

// 获取论文列表
const getPapers = async (params = {}) => {
  const response = await api.get('/papers/', { params });
  return response.data;
};

// 创建论文（需认证）
const createPaper = async (paperData) => {
  const response = await api.post('/papers/', paperData);
  return response.data;
};

// 用户登录
const login = async (username, password) => {
  const formData = new URLSearchParams();
  formData.append('username', username);
  formData.append('password', password);

  const response = await api.post('/auth/login', formData, {
    headers: { 'Content-Type': 'application/x-www-form-urlencoded' },
  });

  localStorage.setItem('token', response.access_token);
  return response;
};
```

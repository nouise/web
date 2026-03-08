# 前后端联调指南

## 快速启动

### 1. 启动后端服务

```bash
cd backend

# 激活虚拟环境（Windows）
venv\Scripts\activate.bat

# 激活虚拟环境（Linux/Mac）
source venv/bin/activate

# 启动后端服务
python -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

后端服务将在 http://localhost:8000 运行
API 文档: http://localhost:8000/docs

### 2. 启动前端服务

```bash
cd frontend

# 安装依赖（如未安装）
npm install

# 启动前端开发服务器
npm run dev
```

前端服务将在 http://localhost:5173 运行

### 3. 访问应用

- 前台首页: http://localhost:5173/
- 登录页面: http://localhost:5173/login
- 管理后台: http://localhost:5173/admin

默认账号: `admin` / `admin123`

---

## API 接口测试

### 健康检查

```bash
curl http://localhost:8000/health
```

### 登录获取 Token

```bash
curl -X POST http://localhost:8000/api/auth/login \
  -H "Content-Type: application/x-www-form-urlencoded" \
  -d "username=admin&password=admin123"
```

### 获取论文列表

```bash
# 公开接口 - 无需认证
curl http://localhost:8000/api/papers/all

# 分页接口
curl "http://localhost:8000/api/papers/?skip=0&limit=10"
```

### 创建论文（需认证）

```bash
curl -X POST http://localhost:8000/api/papers/ \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer <your_token>" \
  -d '{
    "title": "Test Paper",
    "authors": ["Author 1", "Author 2"],
    "venue": "ICML",
    "year": 2024,
    "abstract": "This is a test paper"
  }'
```

---

## 目录结构

```
nouise/
├── backend/               # FastAPI 后端
│   ├── app/
│   │   ├── api/          # API 路由
│   │   ├── core/         # 核心配置
│   │   ├── models/       # 数据模型
│   │   ├── schemas/      # Pydantic 模型
│   │   ├── services/     # 业务逻辑
│   │   └── main.py       # 应用入口
│   ├── alembic/          # 数据库迁移
│   ├── scripts/          # 脚本工具
│   └── requirements.txt  # 依赖列表
│
└── frontend/              # Vue 3 前端
    ├── src/
    │   ├── api/          # API 客户端
    │   ├── components/   # 组件
    │   ├── router/       # 路由配置
    │   ├── stores/       # Pinia Store
    │   ├── views/        # 页面视图
    │   └── main.js       # 应用入口
    └── package.json
```

---

## 前端 API 使用示例

```javascript
import { papersAPI, authAPI } from '@/api'

// 登录
const response = await authAPI.login('admin', 'admin123')
// response: { access_token: '...', token_type: 'bearer' }

// 获取所有论文
const papers = await papersAPI.getAll()
// papers: [{ id: 1, title: '...', ... }]

// 创建论文
await papersAPI.create({
  title: 'New Paper',
  authors: ['Author 1'],
  year: 2024
})

// 更新论文
await papersAPI.update(1, { title: 'Updated Title' })

// 删除论文
await papersAPI.delete(1)
```

---

## 响应格式

### 成功响应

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

### 错误响应

```json
{
  "code": 400,
  "message": "错误信息",
  "data": null
}
```

---

## 常见问题

### 1. CORS 错误

确保前端 vite.config.js 中的代理配置正确：

```javascript
server: {
  proxy: {
    '/api': {
      target: 'http://localhost:8000',
      changeOrigin: true
    }
  }
}
```

### 2. 数据库未初始化

运行初始化脚本：

```bash
cd backend
python scripts/init_db.py
```

### 3. 依赖缺失

后端：
```bash
pip install -r requirements.txt
```

前端：
```bash
npm install
```

---

## 开发建议

1. **使用 VS Code 插件**
   - Vue Language Features (Volar)
   - ESLint
   - Prettier

2. **代码格式化**
   ```bash
   # 前端代码格式化
   cd frontend
   npx prettier --write "src/**/*.{js,vue,css}"
   ```

3. **TypeScript 支持**
   如需 TypeScript 支持，可以：
   - 添加 `.ts` 文件扩展名支持
   - 为 API 添加类型定义
   - 使用 `vue-tsc` 进行类型检查

---

## 生产部署

### 后端部署

```bash
cd backend
# 使用 gunicorn
pip install gunicorn
gunicorn -w 4 -k uvicorn.workers.UvicornWorker app.main:app
```

### 前端构建

```bash
cd frontend
npm run build
# 生成的文件在 dist/ 目录
```

### Docker 部署

```bash
# 构建镜像
docker build -t nouise-backend ./backend

# 运行容器
docker run -p 8000:8000 nouise-backend
```

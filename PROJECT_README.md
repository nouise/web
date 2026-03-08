# 刘易坪个人网站

一个全栈个人网站，用于展示研究论文、项目和技术博客。

## 技术栈

### 后端
- FastAPI - 现代化的 Python Web 框架
- SQLAlchemy - ORM 数据库操作
- PostgreSQL/SQLite - 数据库
- JWT - 身份认证

### 前端
- Vue 3 - 渐进式 JavaScript 框架
- Vite - 快速的前端构建工具
- Element Plus - Vue 3 UI 组件库
- Pinia - Vue 状态管理
- Axios - HTTP 客户端

## 项目结构

```
nouise/
├── backend/              # 后端代码
│   ├── app/
│   │   ├── api/         # API 路由
│   │   ├── core/        # 核心配置
│   │   ├── models/      # 数据模型
│   │   └── schemas/     # Pydantic 模式
│   ├── scripts/         # 工具脚本
│   └── requirements.txt # Python 依赖
├── frontend/            # 前端代码
│   ├── src/
│   │   ├── api/        # API 调用
│   │   ├── components/ # Vue 组件
│   │   ├── router/     # 路由配置
│   │   ├── stores/     # Pinia 状态
│   │   └── views/      # 页面视图
│   └── package.json    # Node 依赖
└── data/               # 初始数据
    ├── papers.json
    ├── projects.json
    └── blogs.json
```

## 快速开始

### 1. 后端设置

```bash
# 进入后端目录
cd backend

# 创建虚拟环境
python -m venv venv

# 激活虚拟环境
# Windows:
venv\Scripts\activate
# Linux/Mac:
source venv/bin/activate

# 安装依赖
pip install -r requirements.txt

# 初始化数据库
python scripts/init_db.py

# 启动后端服务
uvicorn app.main:app --reload
```

后端服务将在 http://localhost:8000 运行

### 2. 前端设置

```bash
# 进入前端目录
cd frontend

# 安装依赖
npm install

# 启动开发服务器
npm run dev
```

前端服务将在 http://localhost:5173 运行

## 默认管理员账号

- 用户名: `admin`
- 密码: `admin123`

**重要**: 首次登录后请立即修改密码！

## 功能特性

- 📄 论文展示 - 展示研究论文，包含摘要、链接等信息
- 🚀 项目展示 - 展示个人项目，支持分类筛选
- ✍️ 技术博客 - 发布技术文章和随笔
- 💬 留言板 - 访客可以留言，管理员可以回复
- 🔐 后台管理 - 管理员登录后可以管理所有内容

## API 文档

启动后端服务后，访问以下地址查看 API 文档：
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

## 部署

### 生产环境配置

1. 修改 `backend/app/core/config.py` 中的配置
2. 使用 PostgreSQL 替代 SQLite
3. 设置强密码和安全的 SECRET_KEY
4. 配置 CORS 允许的域名

### 构建前端

```bash
cd frontend
npm run build
```

构建产物在 `frontend/dist` 目录

## 开发说明

- 后端 API 遵循 RESTful 规范
- 前端使用 Vue 3 Composition API
- 所有 API 请求都通过 `/api` 前缀代理到后端
- 管理功能需要 JWT 认证

## License

MIT

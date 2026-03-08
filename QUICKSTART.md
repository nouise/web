# 快速启动指南

## ✅ 后端已验证可以正常启动

后端服务已经测试通过，可以正常启动！

## 🚀 启动步骤

### 方式一：使用启动脚本（推荐）

#### 1. 启动后端

```bash
# 进入后端目录
cd backend

# Windows 用户
start_backend.bat

# Linux/Mac 用户
chmod +x start_backend.sh
./start_backend.sh
```

后端将在 **http://127.0.0.1:8000** 运行

#### 2. 启动前端（新开一个终端）

```bash
# 进入前端目录
cd frontend

# Windows 用户
start_frontend.bat

# Linux/Mac 用户
chmod +x start_frontend.sh
./start_frontend.sh
```

前端将在 **http://localhost:5173** 运行

### 方式二：手动启动

#### 后端

```bash
cd backend

# 创建虚拟环境（首次运行）
python -m venv venv

# 激活虚拟环境
# Windows:
venv\Scripts\activate
# Linux/Mac:
source venv/bin/activate

# 安装依赖
pip install -r requirements.txt

# 初始化数据库（首次运行）
python scripts/init_db.py

# 启动服务
uvicorn app.main:app --host 127.0.0.1 --port 8000 --reload
```

#### 前端

```bash
cd frontend

# 安装依赖（首次运行）
npm install

# 启动开发服务器
npm run dev
```

## 📋 系统要求

- Python 3.9+
- Node.js 18+
- pip
- npm

## 🔑 默认管理员账号

- **用户名**: `admin`
- **密码**: `admin123`

⚠️ **重要**: 首次登录后请立即修改密码！

## 📚 访问地址

- **前端页面**: http://localhost:5173
- **后端 API**: http://127.0.0.1:8000
- **API 文档**: http://127.0.0.1:8000/docs
- **ReDoc 文档**: http://127.0.0.1:8000/redoc

## ✨ 功能列表

- ✅ 论文展示
- ✅ 项目展示
- ✅ 技术博客
- ✅ 留言板
- ✅ 后台管理
- ✅ JWT 认证

## 🐛 常见问题

### 1. 后端启动失败

**问题**: `ModuleNotFoundError: No module named 'xxx'`

**解决**: 确保已激活虚拟环境并安装所有依赖
```bash
cd backend
venv\Scripts\activate  # Windows
pip install -r requirements.txt
```

### 2. 前端启动失败

**问题**: `Cannot find module 'xxx'`

**解决**: 重新安装依赖
```bash
cd frontend
rm -rf node_modules package-lock.json
npm install
```

### 3. 数据库错误

**问题**: 数据库相关错误

**解决**: 删除数据库文件并重新初始化
```bash
cd backend
rm nouise.db
python scripts/init_db.py
```

### 4. 端口被占用

**问题**: `Address already in use`

**解决**: 更改端口或关闭占用端口的程序
```bash
# 后端使用其他端口
uvicorn app.main:app --port 8001

# 前端使用其他端口
npm run dev -- --port 5174
```

## 📦 已安装的依赖

### 后端
- FastAPI 0.109.0
- Uvicorn 0.27.0
- SQLAlchemy 2.0.25
- Pydantic 2.5.3
- Python-Jose 3.3.0
- Passlib 1.7.4
- Bcrypt 4.0.1
- Email-validator 2.3.0

### 前端
- Vue 3.4.0
- Vue Router 4.2.5
- Pinia 2.1.7
- Axios 1.6.5
- Element Plus 2.5.4
- Vite 5.0.11

## 🎯 下一步

1. 访问 http://localhost:5173 查看前端页面
2. 访问 http://127.0.0.1:8000/docs 查看 API 文档
3. 使用管理员账号登录后台
4. 开始添加你的论文、项目和博客内容

## 📝 开发说明

- 后端代码修改后会自动重载（--reload 模式）
- 前端代码修改后会自动热更新
- 数据存储在 SQLite 数据库 `backend/nouise.db`
- 初始数据来自 `data/` 目录下的 JSON 文件

## 🚢 部署

生产环境部署请参考 `DEPLOYMENT.md` 文档。

---

**祝你使用愉快！** 🎉

# 手动启动指南

## 启动后端

### 1. 打开命令行，进入后端目录
```bash
cd D:\2026\nouise\backend
```

### 2. 激活虚拟环境
```bash
venv\Scripts\activate
```
成功后，命令行前面会显示 `(venv)`

### 3. 启动后端服务
```bash
python -m uvicorn app.main:app --host 127.0.0.1 --port 8000 --reload
```

看到以下信息表示启动成功：
```
INFO:     Uvicorn running on http://127.0.0.1:8000 (Press CTRL+C to quit)
INFO:     Started reloader process
INFO:     Started server process
INFO:     Waiting for application startup.
INFO:     Application startup complete.
```

---

## 启动前端

### 1. 打开新的命令行窗口，进入前端目录
```bash
cd D:\2026\nouise\frontend
```

### 2. 启动前端服务
```bash
npm run dev
```

看到以下信息表示启动成功：
```
VITE v5.x.x  ready in xxx ms

➜  Local:   http://localhost:5173/
➜  Network: use --host to expose
```

---

## 访问网站

打开浏览器访问：http://localhost:5173

---

## 如果遇到问题

### 问题1：虚拟环境不存在
```bash
cd D:\2026\nouise\backend
python -m venv venv
```

### 问题2：缺少依赖包
```bash
cd D:\2026\nouise\backend
venv\Scripts\activate
pip install -r requirements.txt
```

### 问题3：数据库不存在
```bash
cd D:\2026\nouise\backend
venv\Scripts\activate
python scripts\init_db.py
```

### 问题4：前端依赖未安装
```bash
cd D:\2026\nouise\frontend
npm install
```

### 问题5：端口被占用
后端换端口：
```bash
python -m uvicorn app.main:app --host 127.0.0.1 --port 8001 --reload
```

前端换端口：
```bash
npm run dev -- --port 5174
```

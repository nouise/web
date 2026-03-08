#!/bin/bash

echo "==================================="
echo "刘易坪个人网站 - 启动脚本"
echo "==================================="

# 检查是否在项目根目录
if [ ! -d "backend" ] || [ ! -d "frontend" ]; then
    echo "错误: 请在项目根目录运行此脚本"
    exit 1
fi

# 启动后端
echo ""
echo "启动后端服务..."
cd backend

# 检查虚拟环境
if [ ! -d "venv" ]; then
    echo "创建虚拟环境..."
    python -m venv venv
fi

# 激活虚拟环境并安装依赖
source venv/bin/activate
pip install -r requirements.txt

# 初始化数据库
if [ ! -f "nouise.db" ]; then
    echo "初始化数据库..."
    python scripts/init_db.py
fi

# 启动后端（后台运行）
echo "启动 FastAPI 服务器..."
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000 &
BACKEND_PID=$!

cd ..

# 启动前端
echo ""
echo "启动前端服务..."
cd frontend

# 安装依赖
if [ ! -d "node_modules" ]; then
    echo "安装前端依赖..."
    npm install
fi

# 启动前端
echo "启动 Vite 开发服务器..."
npm run dev &
FRONTEND_PID=$!

cd ..

echo ""
echo "==================================="
echo "服务启动成功！"
echo "==================================="
echo "后端服务: http://localhost:8000"
echo "前端服务: http://localhost:5173"
echo "API 文档: http://localhost:8000/docs"
echo ""
echo "管理员账号:"
echo "  用户名: admin"
echo "  密码: admin123"
echo ""
echo "按 Ctrl+C 停止所有服务"
echo "==================================="

# 等待用户中断
trap "kill $BACKEND_PID $FRONTEND_PID; exit" INT
wait

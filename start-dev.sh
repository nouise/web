#!/bin/bash

echo "======================================"
echo "Yiping Liu Website - 启动脚本"
echo "======================================"
echo ""

# 获取脚本所在目录
SCRIPT_DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" && pwd )"

# 检查端口占用
echo "检查端口占用..."
if lsof -Pi :8000 -sTCP:LISTEN -t >/dev/null 2>&1; then
    echo "[警告] 端口 8000 已被占用，后端可能已在运行"
fi
if lsof -Pi :5173 -sTCP:LISTEN -t >/dev/null 2>&1; then
    echo "[警告] 端口 5173 已被占用，前端可能已在运行"
fi
echo ""

# 启动后端
echo "[1/2] 启动后端服务..."
echo "    地址: http://localhost:8000"
echo "    API文档: http://localhost:8000/docs"
echo ""

# 在后台启动后端
cd "$SCRIPT_DIR/backend" || exit
source venv/bin/activate
python -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000 &
BACKEND_PID=$!

# 等待后端启动
sleep 3

# 启动前端
echo "[2/2] 启动前端服务..."
echo "    地址: http://localhost:5173"
echo ""

cd "$SCRIPT_DIR/frontend" || exit
npm run dev &
FRONTEND_PID=$!

# 等待前端启动
sleep 3

echo "======================================"
echo "服务启动完成!"
echo ""
echo "访问地址:"
echo "  - 前台首页: http://localhost:5173"
echo "  - 登录页面: http://localhost:5173/login"
echo "  - 管理后台: http://localhost:5173/admin"
echo "  - API文档:  http://localhost:8000/docs"
echo ""
echo "默认账号: admin / admin123"
echo "======================================"
echo ""
echo "按 Ctrl+C 停止所有服务"

# 捕获退出信号
 trap "kill $BACKEND_PID $FRONTEND_PID 2>/dev/null; exit" INT

# 保持脚本运行
wait

@echo off
chcp 65001 >nul
echo ===================================
echo 刘易坪个人网站 - 启动脚本
echo ===================================

REM 检查是否在项目根目录
if not exist "backend" (
    echo 错误: 请在项目根目录运行此脚本
    pause
    exit /b 1
)

if not exist "frontend" (
    echo 错误: 请在项目根目录运行此脚本
    pause
    exit /b 1
)

REM 启动后端
echo.
echo 启动后端服务...
cd backend

REM 检查虚拟环境
if not exist "venv" (
    echo 创建虚拟环境...
    python -m venv venv
)

REM 激活虚拟环境并安装依赖
call venv\Scripts\activate.bat
pip install -r requirements.txt

REM 初始化数据库
if not exist "nouise.db" (
    echo 初始化数据库...
    python scripts\init_db.py
)

REM 启动后端
echo 启动 FastAPI 服务器...
start "Backend Server" cmd /k "venv\Scripts\activate.bat && uvicorn app.main:app --reload --host 0.0.0.0 --port 8000"

cd ..

REM 启动前端
echo.
echo 启动前端服务...
cd frontend

REM 安装依赖
if not exist "node_modules" (
    echo 安装前端依赖...
    call npm install
)

REM 启动前端
echo 启动 Vite 开发服务器...
start "Frontend Server" cmd /k "npm run dev"

cd ..

echo.
echo ===================================
echo 服务启动成功！
echo ===================================
echo 后端服务: http://localhost:8000
echo 前端服务: http://localhost:5173
echo API 文档: http://localhost:8000/docs
echo.
echo 管理员账号:
echo   用户名: admin
echo   密码: admin123
echo.
echo 关闭命令行窗口即可停止服务
echo ===================================
pause

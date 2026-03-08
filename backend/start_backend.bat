@echo off
chcp 65001 >nul
echo ===================================
echo 后端测试脚本
echo ===================================

cd /d D:\2026\nouise\backend

echo.
echo [1/4] 检查虚拟环境...
if not exist "venv" (
    echo 创建虚拟环境...
    python -m venv venv
)

echo.
echo [2/4] 安装依赖...
call venv\Scripts\activate.bat
pip install -q -r requirements.txt

echo.
echo [3/4] 检查数据库...
if not exist "nouise.db" (
    echo 初始化数据库...
    python scripts\init_db.py
)

echo.
echo [4/4] 启动后端服务...
echo 后端将在 http://127.0.0.1:8000 运行
echo API 文档: http://127.0.0.1:8000/docs
echo.
echo 按 Ctrl+C 停止服务
echo ===================================
echo.

uvicorn app.main:app --host 127.0.0.1 --port 8000 --reload

@echo off
chcp 65001 >nul
echo ===================================
echo 前端测试脚本
echo ===================================

cd /d D:\2026\nouise\frontend

echo.
echo [1/2] 安装依赖...
if not exist "node_modules" (
    echo 正在安装 npm 包...
    call npm install
) else (
    echo 依赖已安装
)

echo.
echo [2/2] 启动前端服务...
echo 前端将在 http://localhost:5173 运行
echo.
echo 按 Ctrl+C 停止服务
echo ===================================
echo.

npm run dev

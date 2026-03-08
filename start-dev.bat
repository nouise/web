@echo off
chcp 65001 >nul
echo ======================================
echo Yiping Liu Website - 启动脚本
echo ======================================
echo.

:: 设置窗口标题
title Yiping Liu Website

:: 检查是否已有服务在运行
echo 检查端口占用...
netstat -ano | findstr :8000 >nul && (
    echo [警告] 端口 8000 已被占用，后端可能已在运行
)
netstat -ano | findstr :5173 >nul && (
    echo [警告] 端口 5173 已被占用，前端可能已在运行
)
echo.

:: 启动后端
echo [1/2] 启动后端服务...
echo     地址: http://localhost:8000
echo     API文档: http://localhost:8000/docs
echo.

start "Backend Server" cmd /k "cd /d "%~dp0backend" && echo 激活虚拟环境... && venv\Scripts\activate.bat && echo 启动 FastAPI 服务... && python -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000"

:: 等待后端启动
timeout /t 3 /nobreak >nul

:: 启动前端
echo [2/2] 启动前端服务...
echo     地址: http://localhost:5173
echo.

start "Frontend Server" cmd /k "cd /d "%~dp0frontend" && echo 启动 Vite 开发服务器... && npm run dev"

:: 等待前端启动
timeout /t 3 /nobreak >nul

echo ======================================
echo 服务启动完成!
echo.
echo 访问地址:
echo   - 前台首页: http://localhost:5173
echo   - 登录页面: http://localhost:5173/login
echo   - 管理后台: http://localhost:5173/admin
echo   - API文档:  http://localhost:8000/docs
echo.
echo 默认账号: admin / admin123
echo ======================================
echo.
echo 按任意键关闭此窗口（不会停止服务）
pause >nul

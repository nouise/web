"""
Yiping Liu Personal Website API

个人网站后端 API，提供论文、项目、博客和留言板管理功能。
"""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.core.config import settings
from app.core.exceptions import add_exception_handlers
from app.api import auth, papers, projects, blogs, messages

# 创建 FastAPI 应用实例
app = FastAPI(
    title="Yiping Liu Personal Website API",
    description="个人网站后端 API - 提供论文、项目、博客和留言板管理",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc",
    openapi_url="/openapi.json",
    contact={
        "name": "Yiping Liu",
        "url": "https://nouise.github.io",
    },
)

# 注册异常处理器
add_exception_handlers(app)

# CORS 配置
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.ALLOWED_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 注册路由
app.include_router(auth.router, prefix="/api")
app.include_router(papers.router, prefix="/api")
app.include_router(projects.router, prefix="/api")
app.include_router(blogs.router, prefix="/api")
app.include_router(messages.router, prefix="/api")


@app.get(
    "/",
    summary="根路径",
    tags=["根"]
)
async def root():
    """API 根路径"""
    return {
        "message": "Welcome to Yiping Liu's Personal Website API",
        "version": "1.0.0",
        "docs": "/docs"
    }


@app.get(
    "/health",
    summary="健康检查",
    tags=["健康"]
)
async def health_check():
    """服务健康检查"""
    return {"status": "healthy", "service": "api"}


@app.get(
    "/api",
    summary="API 信息",
    tags=["根"]
)
async def api_info():
    """获取 API 基本信息"""
    return {
        "name": "Yiping Liu Personal Website API",
        "version": "1.0.0",
        "endpoints": {
            "auth": "/api/auth",
            "papers": "/api/papers",
            "projects": "/api/projects",
            "blogs": "/api/blogs",
            "messages": "/api/messages"
        }
    }


if __name__ == "__main__":
    import uvicorn
    uvicorn.run("app.main:app", host="0.0.0.0", port=8000, reload=True)

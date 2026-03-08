"""异常处理"""
from fastapi import Request
from fastapi.responses import JSONResponse
from fastapi.exceptions import RequestValidationError
from sqlalchemy.exc import IntegrityError, SQLAlchemyError


async def validation_exception_handler(request: Request, exc: RequestValidationError):
    """处理请求参数验证错误"""
    return JSONResponse(
        status_code=422,
        content={
            "code": 422,
            "message": "请求参数验证失败",
            "data": {"detail": exc.errors()}
        }
    )


async def integrity_error_handler(request: Request, exc: IntegrityError):
    """处理数据库完整性错误"""
    return JSONResponse(
        status_code=400,
        content={
            "code": 400,
            "message": "数据完整性错误",
            "data": {"detail": str(exc.orig) if hasattr(exc, 'orig') else str(exc)}
        }
    )


async def sqlalchemy_error_handler(request: Request, exc: SQLAlchemyError):
    """处理数据库错误"""
    return JSONResponse(
        status_code=500,
        content={
            "code": 500,
            "message": "数据库操作失败",
            "data": {"detail": str(exc)}
        }
    )


async def general_exception_handler(request: Request, exc: Exception):
    """处理通用异常"""
    return JSONResponse(
        status_code=500,
        content={
            "code": 500,
            "message": "服务器内部错误",
            "data": {"detail": str(exc)}
        }
    )


def add_exception_handlers(app):
    """注册所有异常处理器"""
    app.add_exception_handler(RequestValidationError, validation_exception_handler)
    app.add_exception_handler(IntegrityError, integrity_error_handler)
    app.add_exception_handler(SQLAlchemyError, sqlalchemy_error_handler)
    app.add_exception_handler(Exception, general_exception_handler)

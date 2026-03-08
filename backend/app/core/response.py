"""统一的响应模型"""
from typing import TypeVar, Generic, Optional, List
from pydantic import BaseModel

T = TypeVar("T")


class ResponseModel(BaseModel, Generic[T]):
    """统一响应格式"""
    code: int = 200
    message: str = "success"
    data: Optional[T] = None


class PaginationData(BaseModel, Generic[T]):
    """分页数据"""
    items: List[T]
    total: int
    page: int
    page_size: int
    total_pages: int


class PaginationResponse(ResponseModel, Generic[T]):
    """分页响应"""
    data: PaginationData[T]


def success_response(data=None, message="success"):
    """成功响应"""
    return {
        "code": 200,
        "message": message,
        "data": data
    }


def error_response(message="error", code=400):
    """错误响应"""
    return {
        "code": code,
        "message": message,
        "data": None
    }

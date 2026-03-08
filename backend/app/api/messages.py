"""留言 API 路由"""
from fastapi import APIRouter, Depends, HTTPException, Request, Query, status
from sqlalchemy.orm import Session
from typing import Optional

from app.core.database import get_db
from app.api.auth import get_current_active_user
from app.models.models import User
from app.schemas.schemas import MessageCreate, MessageResponse
from app.services.message_service import MessageService, get_message_service
from app.core.response import success_response, PaginationData

router = APIRouter(prefix="/messages", tags=["留言"])


def get_message_svc(db: Session = Depends(get_db)) -> MessageService:
    return get_message_service(db)


@router.get(
    "/public",
    response_model=dict,
    summary="获取公开留言列表",
    description="获取所有留言（公开接口）"
)
async def list_public_messages(
    skip: int = Query(0, ge=0, description="跳过的记录数"),
    limit: int = Query(100, ge=1, le=100, description="每页数量"),
    service: MessageService = Depends(get_message_svc)
):
    """获取公开留言"""
    messages, total = service.get_messages(
        skip=skip,
        limit=limit,
        status=None
    )

    # 转换为字典列表
    message_list = [
        {
            "id": m.id,
            "name": m.name,
            "email": m.email,
            "content": m.content,
            "reply": m.reply,
            "status": m.status,
            "created_at": m.created_at.isoformat() if m.created_at else None
        }
        for m in messages
    ]

    return success_response({
        "items": message_list,
        "total": total
    })


@router.get(
    "/",
    response_model=dict,
    summary="获取留言列表",
    description="获取所有留言列表（管理员权限）"
)
async def list_messages(
    skip: int = Query(0, ge=0, description="跳过的记录数"),
    limit: int = Query(10, ge=1, le=100, description="每页数量"),
    status: Optional[str] = Query(None, description="按状态筛选"),
    service: MessageService = Depends(get_message_svc),
    current_user: User = Depends(get_current_active_user)
):
    """获取所有留言（管理员）"""
    messages, total = service.get_messages(
        skip=skip,
        limit=limit,
        status=status
    )

    # 转换为字典列表
    message_list = [
        {
            "id": m.id,
            "name": m.name,
            "email": m.email,
            "content": m.content,
            "reply": m.reply,
            "status": m.status,
            "created_at": m.created_at.isoformat() if m.created_at else None
        }
        for m in messages
    ]

    page = skip // limit + 1 if limit > 0 else 1
    total_pages = (total + limit - 1) // limit if limit > 0 else 1

    return success_response({
        "items": message_list,
        "total": total,
        "page": page,
        "page_size": limit,
        "total_pages": total_pages
    })


@router.get(
    "/stats",
    summary="获取留言统计",
    description="获取留言统计信息（管理员权限）"
)
async def get_message_stats(
    service: MessageService = Depends(get_message_svc),
    current_user: User = Depends(get_current_active_user)
):
    """获取留言统计信息"""
    stats = service.get_message_stats()
    return success_response(stats)


@router.post(
    "/",
    response_model=MessageResponse,
    status_code=status.HTTP_201_CREATED,
    summary="创建留言",
    description="创建新留言（访客接口）"
)
async def create_message(
    message: MessageCreate,
    request: Request,
    service: MessageService = Depends(get_message_svc)
):
    """创建留言（访客）"""
    client_ip = request.client.host
    return service.create_message(message, client_ip)


@router.get(
    "/{message_id}",
    response_model=MessageResponse,
    summary="获取单条留言",
    description="通过ID获取留言详情（管理员权限）"
)
async def retrieve_message(
    message_id: int,
    service: MessageService = Depends(get_message_svc),
    current_user: User = Depends(get_current_active_user)
):
    """获取单条留言"""
    message = service.get_message_by_id(message_id)
    if not message:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="留言不存在"
        )
    return message


@router.put(
    "/{message_id}/reply",
    summary="回复留言",
    description="回复留言（管理员权限）"
)
async def reply_message(
    message_id: int,
    reply: str,
    service: MessageService = Depends(get_message_svc),
    current_user: User = Depends(get_current_active_user)
):
    """回复留言"""
    updated_message = service.reply_message(message_id, reply)
    if not updated_message:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="留言不存在"
        )
    return success_response(message="回复成功")


@router.delete(
    "/{message_id}",
    summary="删除留言",
    description="删除留言（管理员权限）"
)
async def delete_message(
    message_id: int,
    service: MessageService = Depends(get_message_svc),
    current_user: User = Depends(get_current_active_user)
):
    """删除留言"""
    success = service.delete_message(message_id)
    if not success:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="留言不存在"
        )
    return success_response(message="留言删除成功")

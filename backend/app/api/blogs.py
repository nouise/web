"""博客 API 路由"""
from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.orm import Session
from typing import List, Optional

from app.core.database import get_db
from app.api.auth import get_current_active_user
from app.models.models import User
from app.schemas.schemas import BlogCreate, BlogResponse, BlogUpdate
from app.services.blog_service import BlogService, get_blog_service
from app.core.response import success_response, PaginationData

router = APIRouter(prefix="/blogs", tags=["博客"])


def get_blog_svc(db: Session = Depends(get_db)) -> BlogService:
    return get_blog_service(db)


@router.get(
    "/",
    summary="获取博客列表",
    description="支持分页、筛选和搜索的博客列表接口（管理员用）"
)
async def list_blogs(
    skip: int = Query(0, ge=0, description="跳过的记录数"),
    limit: int = Query(10, ge=1, le=100, description="每页数量"),
    category: Optional[str] = Query(None, description="按分类筛选"),
    status: Optional[str] = Query(None, description="按状态筛选"),
    search: Optional[str] = Query(None, description="搜索标题"),
    service: BlogService = Depends(get_blog_svc)
):
    """获取博客列表（支持分页和筛选）"""
    blogs, total = service.get_blogs(
        skip=skip,
        limit=limit,
        category=category,
        status=status,
        search=search
    )

    page = skip // limit + 1 if limit > 0 else 1
    total_pages = (total + limit - 1) // limit if limit > 0 else 1

    return success_response(PaginationData(
        items=blogs,
        total=total,
        page=page,
        page_size=limit,
        total_pages=total_pages
    ))


@router.get(
    "/published",
    summary="获取已发布博客",
    description="获取已发布的博客列表（公开接口）"
)
async def list_published_blogs(
    skip: int = Query(0, ge=0, description="跳过的记录数"),
    limit: int = Query(10, ge=1, le=100, description="每页数量"),
    category: Optional[str] = Query(None, description="按分类筛选"),
    service: BlogService = Depends(get_blog_svc)
):
    """获取已发布的博客列表"""
    blogs, total = service.get_published_blogs(
        skip=skip,
        limit=limit,
        category=category
    )

    page = skip // limit + 1 if limit > 0 else 1
    total_pages = (total + limit - 1) // limit if limit > 0 else 1

    return success_response(PaginationData(
        items=blogs,
        total=total,
        page=page,
        page_size=limit,
        total_pages=total_pages
    ))


@router.get(
    "/all",
    response_model=List[BlogResponse],
    summary="获取所有博客",
    description="获取所有博客列表（不分页，管理员用）"
)
async def list_all_blogs(service: BlogService = Depends(get_blog_svc)):
    """获取所有博客（不分页，管理员用）"""
    return service.get_all_blogs()


@router.get(
    "/{blog_id}",
    response_model=BlogResponse,
    summary="获取单篇博客",
    description="通过ID获取博客详情"
)
async def retrieve_blog(
    blog_id: int,
    service: BlogService = Depends(get_blog_svc)
):
    """获取单篇博客"""
    blog = service.get_blog_by_id(blog_id)
    if not blog:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="博客不存在"
        )
    return blog


@router.post(
    "/",
    response_model=BlogResponse,
    status_code=status.HTTP_201_CREATED,
    summary="创建博客",
    description="创建新博客（需要管理员权限）"
)
async def create_blog(
    blog: BlogCreate,
    service: BlogService = Depends(get_blog_svc),
    current_user: User = Depends(get_current_active_user)
):
    """创建博客（需要管理员权限）"""
    return service.create_blog(blog)


@router.put(
    "/{blog_id}",
    response_model=BlogResponse,
    summary="更新博客",
    description="更新博客信息（需要管理员权限）"
)
async def update_blog(
    blog_id: int,
    blog: BlogUpdate,
    service: BlogService = Depends(get_blog_svc),
    current_user: User = Depends(get_current_active_user)
):
    """更新博客（需要管理员权限）"""
    updated_blog = service.update_blog(blog_id, blog)
    if not updated_blog:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="博客不存在"
        )
    return updated_blog


@router.delete(
    "/{blog_id}",
    summary="删除博客",
    description="删除博客（需要管理员权限）"
)
async def delete_blog(
    blog_id: int,
    service: BlogService = Depends(get_blog_svc),
    current_user: User = Depends(get_current_active_user)
):
    """删除博客（需要管理员权限）"""
    success = service.delete_blog(blog_id)
    if not success:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="博客不存在"
        )
    return success_response(message="博客删除成功")


@router.post(
    "/{blog_id}/view",
    summary="增加浏览量",
    description="增加博客浏览量"
)
async def increment_blog_view(
    blog_id: int,
    service: BlogService = Depends(get_blog_svc)
):
    """增加博客浏览量"""
    views = service.increment_views(blog_id)
    if views is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="博客不存在"
        )
    return success_response({"views": views})

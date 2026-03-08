"""论文 API 路由"""
from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.orm import Session
from typing import List, Optional

from app.core.database import get_db
from app.api.auth import get_current_active_user
from app.models.models import User
from app.schemas.schemas import PaperCreate, PaperResponse, PaperUpdate
from app.services.paper_service import PaperService, get_paper_service
from app.core.response import success_response, PaginationData

router = APIRouter(prefix="/papers", tags=["论文"])


# 依赖注入函数
def get_paper_svc(db: Session = Depends(get_db)) -> PaperService:
    return get_paper_service(db)


@router.get(
    "/",
    summary="获取论文列表",
    description="支持分页、筛选和搜索的论文列表接口"
)
async def list_papers(
    skip: int = Query(0, ge=0, description="跳过的记录数"),
    limit: int = Query(10, ge=1, le=100, description="每页数量"),
    year: Optional[int] = Query(None, description="按年份筛选"),
    venue: Optional[str] = Query(None, description="按会议/期刊筛选"),
    search: Optional[str] = Query(None, description="搜索标题"),
    service: PaperService = Depends(get_paper_svc)
):
    """获取论文列表（支持分页和筛选）"""
    papers, total = service.get_papers(
        skip=skip,
        limit=limit,
        year=year,
        venue=venue,
        search=search
    )

    page = skip // limit + 1 if limit > 0 else 1
    total_pages = (total + limit - 1) // limit if limit > 0 else 1

    return success_response(PaginationData(
        items=papers,
        total=total,
        page=page,
        page_size=limit,
        total_pages=total_pages
    ))


@router.get(
    "/all",
    response_model=List[PaperResponse],
    summary="获取所有论文",
    description="获取所有论文列表（不分页，用于前端展示）"
)
async def list_all_papers(service: PaperService = Depends(get_paper_svc)):
    """获取所有论文（不分页）"""
    return service.get_all_papers()


@router.get(
    "/{paper_id}",
    response_model=PaperResponse,
    summary="获取单篇论文",
    description="通过ID获取论文详情"
)
async def retrieve_paper(
    paper_id: int,
    service: PaperService = Depends(get_paper_svc)
):
    """获取单篇论文"""
    paper = service.get_paper_by_id(paper_id)
    if not paper:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="论文不存在"
        )
    return paper


@router.post(
    "/",
    response_model=PaperResponse,
    status_code=status.HTTP_201_CREATED,
    summary="创建论文",
    description="创建新论文（需要管理员权限）"
)
async def create_paper(
    paper: PaperCreate,
    service: PaperService = Depends(get_paper_svc),
    current_user: User = Depends(get_current_active_user)
):
    """创建论文（需要管理员权限）"""
    return service.create_paper(paper)


@router.put(
    "/{paper_id}",
    response_model=PaperResponse,
    summary="更新论文",
    description="更新论文信息（需要管理员权限）"
)
async def update_paper(
    paper_id: int,
    paper: PaperUpdate,
    service: PaperService = Depends(get_paper_svc),
    current_user: User = Depends(get_current_active_user)
):
    """更新论文（需要管理员权限）"""
    updated_paper = service.update_paper(paper_id, paper)
    if not updated_paper:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="论文不存在"
        )
    return updated_paper


@router.delete(
    "/{paper_id}",
    summary="删除论文",
    description="删除论文（需要管理员权限）"
)
async def delete_paper(
    paper_id: int,
    service: PaperService = Depends(get_paper_svc),
    current_user: User = Depends(get_current_active_user)
):
    """删除论文（需要管理员权限）"""
    success = service.delete_paper(paper_id)
    if not success:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="论文不存在"
        )
    return success_response(message="论文删除成功")

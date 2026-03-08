"""项目 API 路由"""
from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.orm import Session
from typing import List, Optional

from app.core.database import get_db
from app.api.auth import get_current_active_user
from app.models.models import User
from app.schemas.schemas import ProjectCreate, ProjectResponse, ProjectUpdate
from app.services.project_service import ProjectService, get_project_service
from app.core.response import success_response, PaginationData

router = APIRouter(prefix="/projects", tags=["项目"])


def get_project_svc(db: Session = Depends(get_db)) -> ProjectService:
    return get_project_service(db)


@router.get(
    "/",
    summary="获取项目列表",
    description="支持分页、筛选和搜索的项目列表接口"
)
async def list_projects(
    skip: int = Query(0, ge=0, description="跳过的记录数"),
    limit: int = Query(10, ge=1, le=100, description="每页数量"),
    category: Optional[str] = Query(None, description="按分类筛选"),
    status: Optional[str] = Query(None, description="按状态筛选"),
    search: Optional[str] = Query(None, description="搜索标题"),
    service: ProjectService = Depends(get_project_svc)
):
    """获取项目列表（支持分页和筛选）"""
    projects, total = service.get_projects(
        skip=skip,
        limit=limit,
        category=category,
        status=status,
        search=search
    )

    page = skip // limit + 1 if limit > 0 else 1
    total_pages = (total + limit - 1) // limit if limit > 0 else 1

    return success_response(PaginationData(
        items=projects,
        total=total,
        page=page,
        page_size=limit,
        total_pages=total_pages
    ))


@router.get(
    "/all",
    response_model=List[ProjectResponse],
    summary="获取所有项目",
    description="获取所有项目列表（不分页）"
)
async def list_all_projects(service: ProjectService = Depends(get_project_svc)):
    """获取所有项目（不分页）"""
    return service.get_all_projects()


@router.get(
    "/{project_id}",
    response_model=ProjectResponse,
    summary="获取单个项目",
    description="通过ID获取项目详情"
)
async def retrieve_project(
    project_id: int,
    service: ProjectService = Depends(get_project_svc)
):
    """获取单个项目"""
    project = service.get_project_by_id(project_id)
    if not project:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="项目不存在"
        )
    return project


@router.post(
    "/",
    response_model=ProjectResponse,
    status_code=status.HTTP_201_CREATED,
    summary="创建项目",
    description="创建新项目（需要管理员权限）"
)
async def create_project(
    project: ProjectCreate,
    service: ProjectService = Depends(get_project_svc),
    current_user: User = Depends(get_current_active_user)
):
    """创建项目（需要管理员权限）"""
    return service.create_project(project)


@router.put(
    "/{project_id}",
    response_model=ProjectResponse,
    summary="更新项目",
    description="更新项目信息（需要管理员权限）"
)
async def update_project(
    project_id: int,
    project: ProjectUpdate,
    service: ProjectService = Depends(get_project_svc),
    current_user: User = Depends(get_current_active_user)
):
    """更新项目（需要管理员权限）"""
    updated_project = service.update_project(project_id, project)
    if not updated_project:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="项目不存在"
        )
    return updated_project


@router.delete(
    "/{project_id}",
    summary="删除项目",
    description="删除项目（需要管理员权限）"
)
async def delete_project(
    project_id: int,
    service: ProjectService = Depends(get_project_svc),
    current_user: User = Depends(get_current_active_user)
):
    """删除项目（需要管理员权限）"""
    success = service.delete_project(project_id)
    if not success:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="项目不存在"
        )
    return success_response(message="项目删除成功")

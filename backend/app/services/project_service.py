"""Project Service - 业务逻辑层"""
from typing import List, Optional
from sqlalchemy.orm import Session
from app.models.models import Project
from app.schemas.schemas import ProjectCreate, ProjectUpdate


class ProjectService:
    """项目服务类"""

    def __init__(self, db: Session):
        self.db = db

    def get_projects(
        self,
        skip: int = 0,
        limit: int = 10,
        category: Optional[str] = None,
        status: Optional[str] = None,
        search: Optional[str] = None
    ) -> tuple[List[Project], int]:
        """获取项目列表（带分页和筛选）"""
        query = self.db.query(Project)

        if category:
            query = query.filter(Project.category == category)
        if status:
            query = query.filter(Project.status == status)
        if search:
            query = query.filter(Project.title.ilike(f"%{search}%"))

        total = query.count()
        projects = query.order_by(Project.created_at.desc()).offset(skip).limit(limit).all()

        return projects, total

    def get_all_projects(self) -> List[Project]:
        """获取所有项目"""
        return self.db.query(Project).order_by(Project.created_at.desc()).all()

    def get_project_by_id(self, project_id: int) -> Optional[Project]:
        """通过ID获取项目"""
        return self.db.query(Project).filter(Project.id == project_id).first()

    def create_project(self, project: ProjectCreate) -> Project:
        """创建项目"""
        db_project = Project(**project.model_dump())
        self.db.add(db_project)
        self.db.commit()
        self.db.refresh(db_project)
        return db_project

    def update_project(self, project_id: int, project: ProjectUpdate) -> Optional[Project]:
        """更新项目"""
        db_project = self.get_project_by_id(project_id)
        if not db_project:
            return None

        update_data = project.model_dump(exclude_unset=True)
        for key, value in update_data.items():
            setattr(db_project, key, value)

        self.db.commit()
        self.db.refresh(db_project)
        return db_project

    def delete_project(self, project_id: int) -> bool:
        """删除项目"""
        db_project = self.get_project_by_id(project_id)
        if not db_project:
            return False

        self.db.delete(db_project)
        self.db.commit()
        return True


def get_project_service(db: Session) -> ProjectService:
    """获取项目服务实例"""
    return ProjectService(db)

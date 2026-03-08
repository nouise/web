"""Paper Service - 业务逻辑层"""
from typing import List, Optional
from sqlalchemy.orm import Session
from sqlalchemy import func
from app.models.models import Paper
from app.schemas.schemas import PaperCreate, PaperUpdate


class PaperService:
    """论文服务类"""

    def __init__(self, db: Session):
        self.db = db

    def get_papers(
        self,
        skip: int = 0,
        limit: int = 10,
        year: Optional[int] = None,
        venue: Optional[str] = None,
        search: Optional[str] = None
    ) -> tuple[List[Paper], int]:
        """获取论文列表（带分页和筛选）"""
        query = self.db.query(Paper)

        # 应用筛选条件
        if year:
            query = query.filter(Paper.year == year)
        if venue:
            query = query.filter(Paper.venue.ilike(f"%{venue}%"))
        if search:
            query = query.filter(Paper.title.ilike(f"%{search}%"))

        # 获取总数
        total = query.count()

        # 分页查询
        papers = query.order_by(Paper.year.desc()).offset(skip).limit(limit).all()

        return papers, total

    def get_all_papers(self) -> List[Paper]:
        """获取所有论文（不分页）"""
        return self.db.query(Paper).order_by(Paper.year.desc()).all()

    def get_paper_by_id(self, paper_id: int) -> Optional[Paper]:
        """通过ID获取论文"""
        return self.db.query(Paper).filter(Paper.id == paper_id).first()

    def create_paper(self, paper: PaperCreate) -> Paper:
        """创建论文"""
        db_paper = Paper(**paper.model_dump())
        self.db.add(db_paper)
        self.db.commit()
        self.db.refresh(db_paper)
        return db_paper

    def update_paper(self, paper_id: int, paper: PaperUpdate) -> Optional[Paper]:
        """更新论文"""
        db_paper = self.get_paper_by_id(paper_id)
        if not db_paper:
            return None

        update_data = paper.model_dump(exclude_unset=True)
        for key, value in update_data.items():
            setattr(db_paper, key, value)

        self.db.commit()
        self.db.refresh(db_paper)
        return db_paper

    def delete_paper(self, paper_id: int) -> bool:
        """删除论文"""
        db_paper = self.get_paper_by_id(paper_id)
        if not db_paper:
            return False

        self.db.delete(db_paper)
        self.db.commit()
        return True


# 依赖注入函数
def get_paper_service(db: Session) -> PaperService:
    """获取论文服务实例"""
    return PaperService(db)

"""Blog Service - 业务逻辑层"""
from typing import List, Optional
from sqlalchemy.orm import Session
from app.models.models import Blog
from app.schemas.schemas import BlogCreate, BlogUpdate


class BlogService:
    """博客服务类"""

    def __init__(self, db: Session):
        self.db = db

    def get_blogs(
        self,
        skip: int = 0,
        limit: int = 10,
        category: Optional[str] = None,
        status: Optional[str] = None,
        search: Optional[str] = None
    ) -> tuple[List[Blog], int]:
        """获取博客列表（带分页和筛选）"""
        query = self.db.query(Blog)

        if category:
            query = query.filter(Blog.category == category)
        if status:
            query = query.filter(Blog.status == status)
        if search:
            query = query.filter(Blog.title.ilike(f"%{search}%"))

        total = query.count()
        blogs = query.order_by(Blog.created_at.desc()).offset(skip).limit(limit).all()

        return blogs, total

    def get_published_blogs(
        self,
        skip: int = 0,
        limit: int = 10,
        category: Optional[str] = None
    ) -> tuple[List[Blog], int]:
        """获取已发布的博客"""
        query = self.db.query(Blog).filter(Blog.status == "published")

        if category:
            query = query.filter(Blog.category == category)

        total = query.count()
        blogs = query.order_by(Blog.created_at.desc()).offset(skip).limit(limit).all()

        return blogs, total

    def get_all_blogs(self) -> List[Blog]:
        """获取所有博客"""
        return self.db.query(Blog).order_by(Blog.created_at.desc()).all()

    def get_blog_by_id(self, blog_id: int) -> Optional[Blog]:
        """通过ID获取博客"""
        return self.db.query(Blog).filter(Blog.id == blog_id).first()

    def create_blog(self, blog: BlogCreate) -> Blog:
        """创建博客"""
        db_blog = Blog(**blog.model_dump())
        self.db.add(db_blog)
        self.db.commit()
        self.db.refresh(db_blog)
        return db_blog

    def update_blog(self, blog_id: int, blog: BlogUpdate) -> Optional[Blog]:
        """更新博客"""
        db_blog = self.get_blog_by_id(blog_id)
        if not db_blog:
            return None

        update_data = blog.model_dump(exclude_unset=True)
        for key, value in update_data.items():
            setattr(db_blog, key, value)

        self.db.commit()
        self.db.refresh(db_blog)
        return db_blog

    def delete_blog(self, blog_id: int) -> bool:
        """删除博客"""
        db_blog = self.get_blog_by_id(blog_id)
        if not db_blog:
            return False

        self.db.delete(db_blog)
        self.db.commit()
        return True

    def increment_views(self, blog_id: int) -> Optional[int]:
        """增加浏览量"""
        blog = self.get_blog_by_id(blog_id)
        if not blog:
            return None

        blog.views += 1
        self.db.commit()
        return blog.views


def get_blog_service(db: Session) -> BlogService:
    """获取博客服务实例"""
    return BlogService(db)

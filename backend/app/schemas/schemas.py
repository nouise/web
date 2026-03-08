from pydantic import BaseModel, EmailStr
from typing import List, Optional
from datetime import datetime

# Paper Schemas
class PaperBase(BaseModel):
    title: str
    authors: List[str]
    venue: Optional[str] = None
    year: Optional[int] = None
    abstract: Optional[str] = None
    thumbnail: Optional[str] = None
    project_url: Optional[str] = None
    paper_url: Optional[str] = None
    code_url: Optional[str] = None
    arxiv_url: Optional[str] = None
    tags: Optional[List[str]] = []
    highlights: Optional[List[str]] = []

class PaperCreate(PaperBase):
    pass

class PaperUpdate(BaseModel):
    """论文更新模型 - 所有字段可选"""
    title: Optional[str] = None
    authors: Optional[List[str]] = None
    venue: Optional[str] = None
    year: Optional[int] = None
    abstract: Optional[str] = None
    thumbnail: Optional[str] = None
    project_url: Optional[str] = None
    paper_url: Optional[str] = None
    code_url: Optional[str] = None
    arxiv_url: Optional[str] = None
    tags: Optional[List[str]] = None
    highlights: Optional[List[str]] = None

class PaperResponse(PaperBase):
    id: int
    created_at: datetime

    class Config:
        from_attributes = True

# Project Schemas
class ProjectBase(BaseModel):
    title: str
    description: Optional[str] = None
    thumbnail: Optional[str] = None
    category: Optional[str] = None
    tech_stack: Optional[List[str]] = []
    features: Optional[List[str]] = []
    github_url: Optional[str] = None
    demo_url: Optional[str] = None
    status: str = "active"
    tags: Optional[List[str]] = []

class ProjectCreate(ProjectBase):
    pass

class ProjectUpdate(BaseModel):
    """项目更新模型 - 所有字段可选"""
    title: Optional[str] = None
    description: Optional[str] = None
    thumbnail: Optional[str] = None
    category: Optional[str] = None
    tech_stack: Optional[List[str]] = None
    features: Optional[List[str]] = None
    github_url: Optional[str] = None
    demo_url: Optional[str] = None
    status: Optional[str] = None
    tags: Optional[List[str]] = None

class ProjectResponse(ProjectBase):
    id: int
    created_at: datetime

    class Config:
        from_attributes = True

# Blog Schemas
class BlogBase(BaseModel):
    title: str
    content: str
    excerpt: Optional[str] = None
    category: Optional[str] = None
    tags: Optional[List[str]] = []
    thumbnail: Optional[str] = None
    read_time: Optional[str] = None
    status: str = "draft"

class BlogCreate(BlogBase):
    pass

class BlogUpdate(BaseModel):
    """博客更新模型 - 所有字段可选"""
    title: Optional[str] = None
    content: Optional[str] = None
    excerpt: Optional[str] = None
    category: Optional[str] = None
    tags: Optional[List[str]] = None
    thumbnail: Optional[str] = None
    read_time: Optional[str] = None
    status: Optional[str] = None

class BlogResponse(BlogBase):
    id: int
    views: int
    created_at: datetime
    updated_at: Optional[datetime] = None

    class Config:
        from_attributes = True

# Message Schemas
class MessageCreate(BaseModel):
    name: str
    email: EmailStr
    content: str

class MessageResponse(BaseModel):
    id: int
    name: str
    email: str
    content: str
    reply: Optional[str] = None
    status: str
    created_at: datetime

    class Config:
        from_attributes = True

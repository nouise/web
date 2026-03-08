from sqlalchemy import Column, Integer, String, Text, DateTime, Boolean, JSON
from sqlalchemy.sql import func
from app.core.database import Base

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String(50), unique=True, index=True, nullable=False)
    email = Column(String(100), unique=True, index=True, nullable=False)
    hashed_password = Column(String(255), nullable=False)
    role = Column(String(20), default="admin")
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

class Paper(Base):
    __tablename__ = "papers"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(500), nullable=False)
    authors = Column(JSON)  # ["Author1", "Author2"]
    venue = Column(String(200))
    year = Column(Integer)
    abstract = Column(Text)
    thumbnail = Column(String(500))
    project_url = Column(String(500))
    paper_url = Column(String(500))
    code_url = Column(String(500))
    arxiv_url = Column(String(500))
    tags = Column(JSON)  # ["tag1", "tag2"]
    highlights = Column(JSON)  # ["highlight1", "highlight2"]
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())

class Project(Base):
    __tablename__ = "projects"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(200), nullable=False)
    description = Column(Text)
    thumbnail = Column(String(500))
    category = Column(String(100))
    tech_stack = Column(JSON)  # ["Python", "FastAPI"]
    features = Column(JSON)  # ["feature1", "feature2"]
    github_url = Column(String(500))
    demo_url = Column(String(500))
    status = Column(String(20), default="active")  # active, archived
    tags = Column(JSON)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())

class Blog(Base):
    __tablename__ = "blogs"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(200), nullable=False)
    content = Column(Text, nullable=False)
    excerpt = Column(String(500))
    category = Column(String(100))
    tags = Column(JSON)
    thumbnail = Column(String(500))
    read_time = Column(String(20))
    views = Column(Integer, default=0)
    status = Column(String(20), default="draft")  # draft, published
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())

class Message(Base):
    __tablename__ = "messages"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)
    email = Column(String(100), nullable=False)
    content = Column(Text, nullable=False)
    reply = Column(Text)
    status = Column(String(20), default="pending")  # pending, replied
    ip_address = Column(String(50))
    created_at = Column(DateTime(timezone=True), server_default=func.now())

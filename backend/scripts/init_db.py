"""
初始化数据库和创建管理员用户
"""
import sys
from pathlib import Path

# 添加项目根目录到 Python 路径
sys.path.append(str(Path(__file__).parent.parent))

from app.core.database import engine, SessionLocal
from app.models.models import Base, User, Paper, Project, Blog, Message
from app.api.auth import get_password_hash
import json

def init_database():
    """创建所有数据表"""
    print("创建数据库表...")
    Base.metadata.create_all(bind=engine)
    print("数据库表创建成功！")

def create_admin_user():
    """创建管理员用户"""
    db = SessionLocal()
    try:
        # 检查是否已存在管理员
        existing_admin = db.query(User).filter(User.username == "admin").first()
        if existing_admin:
            print("管理员用户已存在")
            return

        # 创建管理员
        admin = User(
            username="admin",
            email="admin@example.com",
            hashed_password=get_password_hash("admin123")
        )
        db.add(admin)
        db.commit()
        print("管理员用户创建成功！")
        print("用户名: admin")
        print("密码: admin123")
        print("请登录后立即修改密码！")
    finally:
        db.close()

def load_initial_data():
    """从 JSON 文件加载初始数据"""
    db = SessionLocal()
    try:
        # 加载论文数据
        papers_file = Path(__file__).parent.parent.parent / "data" / "papers.json"
        if papers_file.exists():
            with open(papers_file, 'r', encoding='utf-8') as f:
                papers_data = json.load(f)
                for paper_data in papers_data:
                    # 映射 links 字段到单独的 URL 字段
                    links = paper_data.pop('links', {})
                    paper = Paper(
                        title=paper_data.get('title'),
                        authors=paper_data.get('authors'),
                        venue=paper_data.get('venue'),
                        year=paper_data.get('year'),
                        abstract=paper_data.get('abstract'),
                        thumbnail=paper_data.get('thumbnail'),
                        project_url=links.get('project'),
                        paper_url=links.get('paper'),
                        code_url=links.get('code'),
                        arxiv_url=links.get('arxiv'),
                        tags=paper_data.get('tags'),
                        highlights=paper_data.get('highlights')
                    )
                    db.add(paper)
            print(f"加载了 {len(papers_data)} 篇论文")

        # 加载项目数据
        projects_file = Path(__file__).parent.parent.parent / "data" / "projects.json"
        if projects_file.exists():
            with open(projects_file, 'r', encoding='utf-8') as f:
                projects_data = json.load(f)
                for project_data in projects_data:
                    # 映射 links 字段到单独的 URL 字段
                    links = project_data.pop('links', {})
                    project = Project(
                        title=project_data.get('title'),
                        description=project_data.get('description'),
                        thumbnail=project_data.get('thumbnail'),
                        category=project_data.get('category'),
                        tech_stack=project_data.get('tech_stack'),
                        features=project_data.get('features'),
                        github_url=links.get('github'),
                        demo_url=links.get('demo'),
                        status=project_data.get('status', 'active'),
                        tags=project_data.get('tags')
                    )
                    db.add(project)
            print(f"加载了 {len(projects_data)} 个项目")

        # 加载博客数据
        blogs_file = Path(__file__).parent.parent.parent / "data" / "blogs.json"
        if blogs_file.exists():
            with open(blogs_file, 'r', encoding='utf-8') as f:
                blogs_data = json.load(f)
                for blog_data in blogs_data:
                    blog = Blog(
                        title=blog_data.get('title'),
                        excerpt=blog_data.get('summary', blog_data.get('excerpt')),
                        content=blog_data.get('content'),
                        tags=blog_data.get('tags'),
                        status=blog_data.get('status', 'published'),
                        views=blog_data.get('views', 0)
                    )
                    db.add(blog)
            print(f"加载了 {len(blogs_data)} 篇博客")

        db.commit()
        print("初始数据加载成功！")
    except Exception as e:
        print(f"加载初始数据时出错: {e}")
        db.rollback()
    finally:
        db.close()

if __name__ == "__main__":
    print("开始初始化数据库...")
    init_database()
    create_admin_user()
    load_initial_data()
    print("\n初始化完成！")
    print("现在可以启动服务器: uvicorn app.main:app --reload")

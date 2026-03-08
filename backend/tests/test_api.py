"""API 测试"""
import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from app.main import app
from app.core.database import Base, get_db

# 使用内存数据库进行测试
SQLALCHEMY_DATABASE_URL = "sqlite:///:memory:"

engine = create_engine(
    SQLALCHEMY_DATABASE_URL,
    connect_args={"check_same_thread": False},
    poolclass=StaticPool,
)
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


def override_get_db():
    try:
        db = TestingSessionLocal()
        yield db
    finally:
        db.close()


app.dependency_overrides[get_db] = override_get_db

client = TestClient(app)


@pytest.fixture(scope="function")
def setup_database():
    """设置测试数据库"""
    Base.metadata.create_all(bind=engine)
    yield
    Base.metadata.drop_all(bind=engine)


def test_health_check():
    """测试健康检查端点"""
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "healthy"}


def test_root():
    """测试根端点"""
    response = client.get("/")
    assert response.status_code == 200
    assert "message" in response.json()


def test_get_papers_empty(setup_database):
    """测试获取空论文列表"""
    response = client.get("/api/papers/all")
    assert response.status_code == 200
    assert response.json() == []


def test_create_and_get_paper(setup_database):
    """测试创建和获取论文"""
    # 首先注册并登录
    client.post("/api/auth/register", params={
        "username": "testuser",
        "email": "test@example.com",
        "password": "testpass123"
    })

    login_response = client.post("/api/auth/login", data={
        "username": "testuser",
        "password": "testpass123"
    })
    token = login_response.json()["access_token"]

    # 创建论文
    paper_data = {
        "title": "Test Paper",
        "authors": ["Test Author"],
        "year": 2024,
        "venue": "Test Conference"
    }
    response = client.post(
        "/api/papers/",
        json=paper_data,
        headers={"Authorization": f"Bearer {token}"}
    )
    assert response.status_code == 200
    data = response.json()
    assert data["title"] == "Test Paper"

    # 获取论文
    response = client.get(f"/api/papers/{data['id']}")
    assert response.status_code == 200
    assert response.json()["title"] == "Test Paper"

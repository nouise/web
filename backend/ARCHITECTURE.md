# 后端架构文档

## 项目概述

本项目是 Yiping Liu 个人网站的后端 API，采用 FastAPI 框架构建，提供论文、项目、博客和留言板的管理功能。

---

## 技术栈

| 组件 | 技术 | 版本 |
|------|------|------|
| Web 框架 | FastAPI | 0.109.0 |
| ORM | SQLAlchemy | 2.0.25 |
| 数据验证 | Pydantic | 2.5.3 |
| 认证 | python-jose + passlib | 3.3.0 |
| 数据库 | SQLite (开发) / PostgreSQL (生产) | - |
| 迁移工具 | Alembic | 1.13.1 |

---

## 架构分层

```
backend/
├── app/
│   ├── api/              # API 路由层 (Controllers)
│   │   ├── auth.py       # 认证路由
│   │   ├── papers.py     # 论文路由
│   │   ├── projects.py   # 项目路由
│   │   ├── blogs.py      # 博客路由
│   │   └── messages.py   # 留言路由
│   ├── core/             # 核心配置
│   │   ├── config.py     # 应用配置
│   │   ├── database.py   # 数据库连接
│   │   ├── response.py   # 统一响应格式
│   │   ├── exceptions.py # 全局异常处理
│   │   └── logging.py    # 日志配置
│   ├── models/           # 数据模型层 (Models)
│   │   └── models.py     # SQLAlchemy ORM 模型
│   ├── schemas/          # 数据验证层 (Schemas)
│   │   └── schemas.py    # Pydantic 模型
│   ├── services/         # 业务逻辑层 (Services)
│   │   ├── paper_service.py
│   │   ├── project_service.py
│   │   ├── blog_service.py
│   │   └── message_service.py
│   └── main.py           # 应用入口
├── alembic/              # 数据库迁移
├── tests/                # 测试文件
└── requirements.txt      # 依赖列表
```

---

## 分层架构说明

### 1. API 路由层 (api/)

负责处理 HTTP 请求和响应：
- 接收请求参数
- 调用 Service 层处理业务
- 返回统一格式的响应
- 处理认证和授权

**设计原则**:
- 路由函数保持简洁，只负责参数处理和响应
- 业务逻辑委托给 Service 层
- 使用依赖注入获取服务和数据库会话

### 2. 业务逻辑层 (services/)

封装核心业务逻辑：
- 数据库查询和操作
- 业务规则验证
- 数据转换和处理

**设计原则**:
- 每个 Service 类对应一个业务领域
- 提供清晰的方法接口
- 支持依赖注入，便于测试

### 3. 数据模型层 (models/)

定义数据库模型：
- SQLAlchemy ORM 模型
- 表结构和关系定义

### 4. 数据验证层 (schemas/)

定义数据验证和序列化：
- Pydantic 模型
- 请求/响应数据验证
- 自动类型转换

---

## 核心特性

### 1. 统一响应格式

所有 API 返回统一的响应结构：

```json
{
  "code": 200,
  "message": "success",
  "data": { ... }
}
```

分页响应：
```json
{
  "code": 200,
  "message": "success",
  "data": {
    "items": [...],
    "total": 100,
    "page": 1,
    "page_size": 10,
    "total_pages": 10
  }
}
```

### 2. 全局异常处理

- 请求参数验证错误 (422)
- 数据库完整性错误 (400)
- 认证失败错误 (401)
- 资源不存在错误 (404)
- 通用服务器错误 (500)

### 3. JWT 认证

- 基于 OAuth2 的 Bearer Token 认证
- Token 过期时间可配置
- 支持密码修改功能

### 4. 分页和筛选

所有列表接口支持：
- 分页 (skip, limit)
- 字段筛选 (category, status, year 等)
- 全文搜索 (search)

---

## API 列表

### 认证接口

| 方法 | 路径 | 描述 | 认证 |
|------|------|------|------|
| POST | /api/auth/login | 用户登录 | 否 |
| POST | /api/auth/register | 用户注册 | 否 |
| GET | /api/auth/me | 获取当前用户 | 是 |
| POST | /api/auth/change-password | 修改密码 | 是 |

### 论文接口

| 方法 | 路径 | 描述 | 认证 |
|------|------|------|------|
| GET | /api/papers/ | 获取论文列表（分页） | 否 |
| GET | /api/papers/all | 获取所有论文 | 否 |
| GET | /api/papers/{id} | 获取单篇论文 | 否 |
| POST | /api/papers/ | 创建论文 | 是 |
| PUT | /api/papers/{id} | 更新论文 | 是 |
| DELETE | /api/papers/{id} | 删除论文 | 是 |

### 项目接口

| 方法 | 路径 | 描述 | 认证 |
|------|------|------|------|
| GET | /api/projects/ | 获取项目列表（分页） | 否 |
| GET | /api/projects/all | 获取所有项目 | 否 |
| GET | /api/projects/{id} | 获取单个项目 | 否 |
| POST | /api/projects/ | 创建项目 | 是 |
| PUT | /api/projects/{id} | 更新项目 | 是 |
| DELETE | /api/projects/{id} | 删除项目 | 是 |

### 博客接口

| 方法 | 路径 | 描述 | 认证 |
|------|------|------|------|
| GET | /api/blogs/ | 获取博客列表（管理员） | 否 |
| GET | /api/blogs/published | 获取已发布博客 | 否 |
| GET | /api/blogs/all | 获取所有博客 | 否 |
| GET | /api/blogs/{id} | 获取单篇博客 | 否 |
| POST | /api/blogs/ | 创建博客 | 是 |
| PUT | /api/blogs/{id} | 更新博客 | 是 |
| DELETE | /api/blogs/{id} | 删除博客 | 是 |
| POST | /api/blogs/{id}/view | 增加浏览量 | 否 |

### 留言接口

| 方法 | 路径 | 描述 | 认证 |
|------|------|------|------|
| GET | /api/messages/ | 获取留言列表 | 是 |
| GET | /api/messages/stats | 获取留言统计 | 是 |
| GET | /api/messages/{id} | 获取单条留言 | 是 |
| POST | /api/messages/ | 创建留言 | 否 |
| PUT | /api/messages/{id}/reply | 回复留言 | 是 |
| DELETE | /api/messages/{id} | 删除留言 | 是 |

---

## 代码优化点

### 1. Service 层分离

**优化前**:
```python
@router.get("/{id}")
async def get_paper(id: int, db: Session = Depends(get_db)):
    paper = db.query(Paper).filter(Paper.id == id).first()
    if not paper:
        raise HTTPException(404, "Paper not found")
    return paper
```

**优化后**:
```python
# Service 层
class PaperService:
    def get_paper_by_id(self, paper_id: int) -> Optional[Paper]:
        return self.db.query(Paper).filter(Paper.id == paper_id).first()

# 路由层
@router.get("/{id}")
async def get_paper(id: int, service: PaperService = Depends(get_paper_svc)):
    paper = service.get_paper_by_id(id)
    if not paper:
        raise HTTPException(404, "Paper not found")
    return paper
```

**好处**:
- 业务逻辑与路由分离
- 便于单元测试
- 代码复用性更高

### 2. 依赖注入

使用 FastAPI 的依赖注入系统管理服务和数据库会话：

```python
def get_paper_svc(db: Session = Depends(get_db)) -> PaperService:
    return get_paper_service(db)

@router.get("/")
async def list_papers(service: PaperService = Depends(get_paper_svc)):
    return service.get_papers()
```

### 3. 统一错误处理

全局异常处理器统一处理所有错误：

```python
async def validation_exception_handler(request: Request, exc: RequestValidationError):
    return JSONResponse(
        status_code=422,
        content={"code": 422, "message": "请求参数验证失败", "data": {...}}
    )
```

### 4. 响应模型优化

使用 Pydantic 模型确保响应数据一致性：

```python
@router.get("/{id}", response_model=PaperResponse)
async def get_paper(id: int, ...):
    return paper
```

---

## 运行和部署

### 开发环境

```bash
# 安装依赖
pip install -r requirements.txt

# 初始化数据库
python scripts/init_db.py

# 运行服务器
uvicorn app.main:app --reload
```

### 数据库迁移

```bash
# 创建迁移
alembic revision --autogenerate -m "描述"

# 执行迁移
alembic upgrade head

# 回滚迁移
alembic downgrade -1
```

### 测试

```bash
# 运行测试
pytest tests/

# 运行测试并生成覆盖率报告
pytest tests/ --cov=app --cov-report=html
```

### Docker 部署

```bash
# 构建镜像
docker build -t yiping-backend .

# 运行容器
docker run -p 8000:8000 yiping-backend
```

---

## 下一步优化建议

1. **缓存层**: 添加 Redis 缓存热点数据
2. **文件上传**: 实现文件上传和存储功能
3. **日志监控**: 集成日志收集和监控系统
4. **API 限流**: 添加请求频率限制
5. **数据导出**: 添加数据导出功能 (PDF, Excel)
6. **多语言**: 支持 i18n 国际化

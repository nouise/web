# 生产环境 PostgreSQL 配置建议

## 1. 数据库连接池配置
# 在 database.py 中修改

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from app.core.config import settings

# 生产环境连接池配置
engine = create_engine(
    settings.DATABASE_URL,
    pool_size=10,              # 连接池大小
    max_overflow=20,           # 超出池大小后最多创建的连接
    pool_timeout=30,           # 获取连接的超时时间
    pool_recycle=1800,         # 连接回收时间（秒）
    pool_pre_ping=True,        # 连接前 ping 测试
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

## 2. PostgreSQL 配置优化 (postgresql.conf)

# 连接配置
max_connections = 200
shared_buffers = 256MB
effective_cache_size = 1GB
work_mem = 4MB
maintenance_work_mem = 64MB

# 写入性能
wal_buffers = 16MB
max_wal_size = 1GB
min_wal_size = 80MB

# 并发控制
max_worker_processes = 8
max_parallel_workers_per_gather = 4
max_parallel_workers = 8

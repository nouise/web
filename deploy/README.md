# 生产环境部署指南

## 快速开始

### 1. 准备服务器

推荐配置：
- **CPU**: 2 核+
- **内存**: 4GB+
- **磁盘**: 20GB+
- **系统**: Ubuntu 22.04 LTS / CentOS 8+

### 2. 安装 Docker 和 Docker Compose

```bash
# Ubuntu
curl -fsSL https://get.docker.com | sh
sudo usermod -aG docker $USER

# 安装 Docker Compose
sudo curl -L "https://github.com/docker/compose/releases/latest/download/docker-compose-$(uname -s)-$(uname -m)" -o /usr/local/bin/docker-compose
sudo chmod +x /usr/local/bin/docker-compose
```

### 3. 部署应用

```bash
# 克隆代码
git clone <your-repo-url> nouise
cd nouise

# 配置环境变量
cp backend/.env.example backend/.env
# 编辑 .env 文件，设置生产环境配置

# 构建并启动
cd deploy
docker-compose up -d

# 查看日志
docker-compose logs -f
```

### 4. 数据库迁移

```bash
# 执行数据库迁移
docker-compose exec backend alembic upgrade head
```

### 5. 配置 Nginx SSL

```bash
# 使用 Let's Encrypt 获取 SSL 证书
certbot --nginx -d your-domain.com

# 或手动配置证书
# 将证书文件放在 deploy/ssl/ 目录
```

## 性能优化检查清单

### 数据库优化
- [ ] 切换到 PostgreSQL
- [ ] 配置连接池
- [ ] 添加数据库索引
- [ ] 配置主从复制（高并发时）

### 缓存优化
- [ ] 添加 Redis 缓存
- [ ] 配置 API 响应缓存
- [ ] 配置 CDN 缓存静态资源

### 后端优化
- [ ] 使用 Gunicorn 多 Worker
- [ ] 启用预加载
- [ ] 配置自动重启（防止内存泄漏）

### 前端优化
- [ ] 启用 CDN
- [ ] 配置 Gzip/Brotli 压缩
- [ ] 图片懒加载
- [ ] 静态资源长期缓存

### 安全优化
- [ ] 配置 HTTPS
- [ ] 设置安全响应头
- [ ] 配置限流
- [ ] 定期备份数据

## 监控和维护

### 查看服务状态
```bash
docker-compose ps
docker-compose stats
```

### 日志管理
```bash
# 查看所有日志
docker-compose logs -f

# 查看特定服务日志
docker-compose logs -f backend
```

### 备份数据
```bash
# 备份 PostgreSQL
docker-compose exec postgres pg_dump -U nouise nouise > backup.sql

# 备份 Redis
docker-compose exec redis redis-cli BGSAVE
```

### 更新部署
```bash
# 拉取最新代码
git pull

# 重建并重启
docker-compose up -d --build

# 执行迁移
docker-compose exec backend alembic upgrade head
```

## 故障排查

### 服务无法启动
```bash
# 检查日志
docker-compose logs backend

# 检查配置
docker-compose config
```

### 数据库连接失败
- 检查 PostgreSQL 是否运行：`docker-compose ps postgres`
- 检查数据库凭据是否正确
- 检查网络连接：`docker network ls`

### 性能问题
- 检查 CPU 和内存使用：`docker stats`
- 查看数据库慢查询日志
- 检查 Redis 缓存命中率

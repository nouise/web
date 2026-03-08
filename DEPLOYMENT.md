# 部署指南

本文档介绍如何将个人网站部署到生产环境。

## 部署架构

```
用户浏览器
    ↓
Nginx (反向代理)
    ↓
    ├─→ 前端静态文件 (Vue 构建产物)
    └─→ 后端 API (FastAPI + Gunicorn)
         ↓
    PostgreSQL 数据库
```

## 准备工作

### 1. 服务器要求

- 操作系统: Ubuntu 20.04+ / CentOS 7+
- Python 3.9+
- Node.js 18+
- PostgreSQL 13+
- Nginx

### 2. 安装依赖

```bash
# 更新系统
sudo apt update && sudo apt upgrade -y

# 安装 Python 和 pip
sudo apt install python3 python3-pip python3-venv -y

# 安装 Node.js
curl -fsSL https://deb.nodesource.com/setup_18.x | sudo -E bash -
sudo apt install nodejs -y

# 安装 PostgreSQL
sudo apt install postgresql postgresql-contrib -y

# 安装 Nginx
sudo apt install nginx -y
```

## 后端部署

### 1. 配置数据库

```bash
# 切换到 postgres 用户
sudo -u postgres psql

# 创建数据库和用户
CREATE DATABASE nouise_db;
CREATE USER nouise_user WITH PASSWORD 'your_secure_password';
GRANT ALL PRIVILEGES ON DATABASE nouise_db TO nouise_user;
\q
```

### 2. 配置后端

```bash
# 克隆项目
cd /var/www
git clone <your-repo-url> nouise
cd nouise/backend

# 创建虚拟环境
python3 -m venv venv
source venv/bin/activate

# 安装依赖
pip install -r requirements.txt
pip install gunicorn psycopg2-binary

# 修改配置文件
nano app/core/config.py
```

修改 `config.py`:

```python
class Settings(BaseSettings):
    DATABASE_URL: str = "postgresql://nouise_user:your_secure_password@localhost/nouise_db"
    SECRET_KEY: str = "your-very-secure-secret-key-change-this"
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30
    ALLOWED_ORIGINS: list = ["https://yourdomain.com"]
```

### 3. 初始化数据库

```bash
python scripts/init_db.py
```

### 4. 配置 Systemd 服务

创建 `/etc/systemd/system/nouise-backend.service`:

```ini
[Unit]
Description=Nouise Backend API
After=network.target

[Service]
Type=notify
User=www-data
Group=www-data
WorkingDirectory=/var/www/nouise/backend
Environment="PATH=/var/www/nouise/backend/venv/bin"
ExecStart=/var/www/nouise/backend/venv/bin/gunicorn app.main:app \
    --workers 4 \
    --worker-class uvicorn.workers.UvicornWorker \
    --bind 127.0.0.1:8000 \
    --access-logfile /var/log/nouise/access.log \
    --error-logfile /var/log/nouise/error.log

[Install]
WantedBy=multi-user.target
```

启动服务:

```bash
# 创建日志目录
sudo mkdir -p /var/log/nouise
sudo chown www-data:www-data /var/log/nouise

# 启动服务
sudo systemctl daemon-reload
sudo systemctl start nouise-backend
sudo systemctl enable nouise-backend
sudo systemctl status nouise-backend
```

## 前端部署

### 1. 构建前端

```bash
cd /var/www/nouise/frontend

# 安装依赖
npm install

# 构建生产版本
npm run build
```

构建产物在 `dist` 目录。

### 2. 配置 Nginx

创建 `/etc/nginx/sites-available/nouise`:

```nginx
server {
    listen 80;
    server_name yourdomain.com www.yourdomain.com;

    # 前端静态文件
    location / {
        root /var/www/nouise/frontend/dist;
        try_files $uri $uri/ /index.html;
    }

    # 后端 API 代理
    location /api {
        proxy_pass http://127.0.0.1:8000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }

    # API 文档
    location /docs {
        proxy_pass http://127.0.0.1:8000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }

    location /redoc {
        proxy_pass http://127.0.0.1:8000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }
}
```

启用站点:

```bash
sudo ln -s /etc/nginx/sites-available/nouise /etc/nginx/sites-enabled/
sudo nginx -t
sudo systemctl restart nginx
```

## SSL 证书配置

使用 Let's Encrypt 免费 SSL 证书:

```bash
# 安装 Certbot
sudo apt install certbot python3-certbot-nginx -y

# 获取证书
sudo certbot --nginx -d yourdomain.com -d www.yourdomain.com

# 自动续期
sudo certbot renew --dry-run
```

## 维护

### 查看日志

```bash
# 后端日志
sudo journalctl -u nouise-backend -f

# Nginx 日志
sudo tail -f /var/log/nginx/access.log
sudo tail -f /var/log/nginx/error.log
```

### 更新代码

```bash
cd /var/www/nouise

# 拉取最新代码
git pull

# 更新后端
cd backend
source venv/bin/activate
pip install -r requirements.txt
sudo systemctl restart nouise-backend

# 更新前端
cd ../frontend
npm install
npm run build
```

### 数据库备份

```bash
# 备份数据库
pg_dump -U nouise_user nouise_db > backup_$(date +%Y%m%d).sql

# 恢复数据库
psql -U nouise_user nouise_db < backup_20260306.sql
```

## 性能优化

### 1. 启用 Gzip 压缩

在 Nginx 配置中添加:

```nginx
gzip on;
gzip_vary on;
gzip_min_length 1024;
gzip_types text/plain text/css text/xml text/javascript application/javascript application/json;
```

### 2. 配置缓存

```nginx
location ~* \.(jpg|jpeg|png|gif|ico|css|js)$ {
    expires 1y;
    add_header Cache-Control "public, immutable";
}
```

### 3. 数据库连接池

在 `database.py` 中配置:

```python
engine = create_engine(
    settings.DATABASE_URL,
    pool_size=20,
    max_overflow=40,
    pool_pre_ping=True
)
```

## 监控

### 1. 使用 PM2 (可选)

```bash
npm install -g pm2
pm2 start "gunicorn app.main:app --workers 4 --worker-class uvicorn.workers.UvicornWorker --bind 127.0.0.1:8000" --name nouise-backend
pm2 save
pm2 startup
```

### 2. 监控工具

- Prometheus + Grafana
- New Relic
- Datadog

## 安全建议

1. 定期更新系统和依赖包
2. 使用强密码和 SECRET_KEY
3. 配置防火墙 (UFW)
4. 限制 API 请求频率
5. 定期备份数据库
6. 使用 HTTPS
7. 配置 CORS 白名单

## 故障排查

### 后端无法启动

```bash
# 检查服务状态
sudo systemctl status nouise-backend

# 查看详细日志
sudo journalctl -u nouise-backend -n 100
```

### 前端无法访问

```bash
# 检查 Nginx 配置
sudo nginx -t

# 查看 Nginx 日志
sudo tail -f /var/log/nginx/error.log
```

### 数据库连接失败

```bash
# 检查 PostgreSQL 状态
sudo systemctl status postgresql

# 测试连接
psql -U nouise_user -d nouise_db -h localhost
```

## 联系方式

如有问题，请联系管理员或提交 Issue。

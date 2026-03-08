# Gunicorn 配置文件
# 用于生产环境高性能部署

import os
import multiprocessing

# 绑定地址
bind = "0.0.0.0:8000"

# Worker 数量 - 通常 (2 x CPU核心) + 1
# 对于 I/O 密集型应用（如数据库查询），可以适当增加
workers = multiprocessing.cpu_count() * 2 + 1

# Worker 类型 - 使用 Uvicorn 的 ASGI worker
worker_class = "uvicorn.workers.UvicornWorker"

# 每个 worker 的线程数（对于 uvicorn worker 此配置无效）
threads = 1

# 连接队列大小
backlog = 2048

# Worker 超时时间（秒）
timeout = 120

# 优雅重启时间
graceful_timeout = 30

# keepalive 连接时间
keepalive = 5

# 最大请求数 - 超过后 worker 自动重启（防止内存泄漏）
max_requests = 10000
max_requests_jitter = 1000  # 随机抖动，防止同时重启

# 日志配置
accesslog = "-"  # 输出到 stdout
errorlog = "-"   # 输出到 stderr
loglevel = "info"

# 访问日志格式
access_log_format = '%(h)s %(l)s %(u)s %(t)s "%(r)s" %(s)s %(b)s "%(f)s" "%(a)s" %(D)s'

# 进程名称
proc_name = "nouise-api"

# PID 文件
pidfile = "/tmp/nouise-api.pid"

# 是否守护进程（使用 Docker 时应设为 False）
daemon = False

# 预加载应用（节省内存）
preload_app = True

# 工作模式
worker_tmp_dir = "/dev/shm"  # 使用内存作为临时目录

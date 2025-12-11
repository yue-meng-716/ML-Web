# 1. 选择基础镜像（用Python3.11的轻量版本）
FROM python:3.11-slim

# 2. 设置Docker内的工作目录（后续命令都在这个目录执行）
WORKDIR /app

# 3. 复制项目的依赖文件到Docker内
COPY requirements.txt .

# 4. 安装项目依赖（--no-cache-dir减少镜像体积）
RUN pip install --no-cache-dir -r requirements.txt

# 5. 把整个项目代码复制到Docker内的工作目录
COPY . .

# 6. 设置容器启动时执行的命令（就是运行你的main.py）
CMD ["python", "main.py"]
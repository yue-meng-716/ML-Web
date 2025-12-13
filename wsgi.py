# wsgi.py
import os
from app import create_app

# 调用工厂函数创建应用实例
app = create_app()

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 10000))
    host = os.environ.get("HOST", "0.0.0.0")
    app.run(host=host, port=port)
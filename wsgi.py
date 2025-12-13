# wsgi.py
from app import create_app

# 调用工厂函数创建应用实例
app = create_app()

if __name__ == "__main__":
    app.run()
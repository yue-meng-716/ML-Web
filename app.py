"""
Flask Web应用主文件 - 鸢尾花分类预测系统
"""
import os
from flask import Flask
from dotenv import load_dotenv
from src.utils.logger import logger
from web_predictor import load_model  # 新增：导入模型加载函数 （必须确保web_predictor.py里有load_model）

# 加载环境变量
load_dotenv()

def create_app():
    """创建Flask应用工厂函数"""
    app = Flask(__name__)
    
    # 基础配置（原代码不变）
    app.config['SECRET_KEY'] = os.getenv('SECRET_KEY', 'dev-secret-key-change-in-production')
    # 数据库配置：支持Render平台 - Render默认提供DATABASE_URL环境变量，本地开发用默认值 fallback
    app.config['SQLALCHEMY_DATABASE_URI'] = os.getenv('DATABASE_URL', 'postgresql://username:password@localhost/iris_db')
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
    
    # 新增：加载模型（仅在应用启动时加载一次，存入app.config供全局调用）
    try:
        app.config['IRIS_MODEL'] = load_model()  # 调用web_predictor里的load_model加载模型
        logger.info("✅ 鸢尾花分类模型加载成功（应用工厂中）")
    except Exception as e:
        logger.error(f"❌ 模型加载失败: {str(e)}")
        raise  # 模型加载失败直接终止应用，避免后续报错
    
    # 注册蓝图/路由（原代码不变，但要确保在“加载模型之后”执行）
    from web_routes import main_bp
    app.register_blueprint(main_bp)
    
    # 初始化数据库（原代码不变）
    from web_database import init_app
    init_app(app)
    
    return app

if __name__ == '__main__':
    # 创建应用（原代码不变）
    app = create_app()
    
    # 获取端口配置（原代码不变）
    port = int(os.getenv('PORT', 5000))
    debug_mode = os.getenv('FLASK_ENV', 'development') == 'development'
    
    logger.info("="*50)
    logger.info(f"鸢尾花分类预测Web应用启动")
    logger.info(f"访问地址: http://127.0.0.1:{port}")
    logger.info(f"调试模式: {debug_mode}")
    logger.info("="*50)
    
    # 运行应用（原代码不变）
    app.run(host='0.0.0.0', port=port, debug=debug_mode)
app = create_app()
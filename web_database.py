"""
数据库操作模块 - PostgreSQL数据库连接和操作
"""
import os
from datetime import datetime
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy.exc import SQLAlchemyError
from src.utils.logger import logger

# 创建SQLAlchemy实例
db = SQLAlchemy()

class IrisPrediction(db.Model):
    """鸢尾花预测结果数据库模型"""
    __tablename__ = 'iris_predictions'
    
    id = db.Column(db.Integer, primary_key=True)
    sepal_length = db.Column(db.Float, nullable=False)
    sepal_width = db.Column(db.Float, nullable=False)
    petal_length = db.Column(db.Float, nullable=False)
    petal_width = db.Column(db.Float, nullable=False)
    prediction = db.Column(db.String(50), nullable=False)  # 预测的鸢尾花种类
    # 调整参数顺序：位置参数（类型、约束）在前，关键字参数在后
    confidence = db.Column(
        db.Float,
        # 位置参数：CheckConstraint移到关键字参数前面
        db.CheckConstraint('confidence >= 0 AND confidence <= 1', name='check_confidence_range'),
        nullable=False  # 关键字参数
    )# 置信度
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    def __repr__(self):
        return f'<Prediction {self.id}: {self.prediction}>'
    
    def to_dict(self):
        """转换为字典格式"""
        return {
            'id': self.id,
            'sepal_length': self.sepal_length,
            'sepal_width': self.sepal_width,
            'petal_length': self.petal_length,
            'petal_width': self.petal_width,
            'prediction': self.prediction,
            'confidence': self.confidence,
            'created_at': self.created_at.strftime('%Y-%m-%d %H:%M:%S')
        }

def init_app(app):
    """初始化数据库应用"""
    db.init_app(app)
    
    with app.app_context():
        try:
            # 创建所有表
            db.create_all()
            logger.info("✅ 数据库初始化成功")
        except SQLAlchemyError as e:
            logger.error(f"❌ 数据库初始化失败: {str(e)}")
            raise

def save_prediction(sepal_length, sepal_width, petal_length, petal_width, prediction, confidence):
    """保存预测结果到数据库"""
    try:
        new_prediction = IrisPrediction(
            sepal_length=sepal_length,
            sepal_width=sepal_width,
            petal_length=petal_length,
            petal_width=petal_width,
            prediction=prediction,
            confidence=confidence
        )
        
        db.session.add(new_prediction)
        db.session.commit()
        logger.info(f"✅ 预测结果已保存到数据库，ID: {new_prediction.id}")
        return new_prediction.id
    except SQLAlchemyError as e:
        db.session.rollback()
        logger.error(f"❌ 保存预测结果失败: {str(e)}")
        raise

def get_recent_predictions(limit=10):
    """获取最近的预测记录"""
    try:
        predictions = IrisPrediction.query.order_by(
            IrisPrediction.created_at.desc()
        ).limit(limit).all()
        
        return [pred.to_dict() for pred in predictions]
    except SQLAlchemyError as e:
        logger.error(f"❌ 获取预测记录失败: {str(e)}")
        return []
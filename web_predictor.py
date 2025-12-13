"""
Web预测模块 - 专门为Web应用设计的预测功能
"""
import joblib
import numpy as np
import os
from src.utils.config import load_config
from src.utils.logger import logger

# 加载配置
config = load_config()
# 修改为：
relative_path = config["model"]["save_path"]
if relative_path.startswith('./'):
    relative_path = relative_path[2:]

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MODEL_SAVE_PATH = os.path.join(BASE_DIR, relative_path)

# 鸢尾花种类映射
FLOWER_NAMES = {
    0: "山鸢尾 (Iris-setosa)",
    1: "变色鸢尾 (Iris-versicolor)",
    2: "维吉尼亚鸢尾 (Iris-virginica)"
}

def load_model():
    """加载训练好的模型"""
    try:
        model = joblib.load(MODEL_SAVE_PATH)
        logger.info(f"✅ 模型加载成功: {MODEL_SAVE_PATH}")
        logger.info(f"模型信息: {model.__class__.__name__}")
        logger.info(f"特征数量: {model.n_features_in_}")
        return model
    except Exception as e:
        logger.error(f"❌ 模型加载失败: {str(e)}")
        raise

def predict_iris(model, input_data):
    """
    预测鸢尾花种类
    
    Args:
        model: 训练好的模型
        input_data: 输入的特征数据 (numpy array)
    
    Returns:
        tuple: (预测种类名称, 置信度, 各类别概率)
    """
    try:
        # 验证输入数据
        if input_data.shape[1] != 4:
            raise ValueError(f"输入数据应有4个特征，当前有{input_data.shape[1]}个")
        
        # 进行预测
        predicted_class = model.predict(input_data)[0]
        predicted_proba = model.predict_proba(input_data)[0]
        
        # 获取置信度（最大概率）
        confidence = np.max(predicted_proba)
        
        # 获取种类名称
        species_name = FLOWER_NAMES.get(predicted_class, "未知种类")
        
        # 格式化概率
        probabilities = {}
        for class_idx, prob in enumerate(predicted_proba):
            class_name = FLOWER_NAMES.get(class_idx, f"Class {class_idx}")
            probabilities[class_name] = f"{prob:.1%}"
        
        logger.info(f"预测结果: {species_name}, 置信度: {confidence:.2%}")
        logger.info(f"各类别概率: {probabilities}")
        
        return species_name, confidence, probabilities
    
    except AttributeError as e:
        logger.error(f"模型没有 predict 或 predict_proba 方法: {str(e)}")
        raise
    except Exception as e:
        logger.error(f"预测过程中出错: {str(e)}")
        raise

def get_feature_ranges():
    """获取特征值的合理范围（用于前端验证）"""
    return {
        'sepal_length': {'min': 4.0, 'max': 8.0, 'step': 0.1},
        'sepal_width': {'min': 2.0, 'max': 4.5, 'step': 0.1},
        'petal_length': {'min': 1.0, 'max': 7.0, 'step': 0.1},
        'petal_width': {'min': 0.1, 'max': 2.5, 'step': 0.1}
    }
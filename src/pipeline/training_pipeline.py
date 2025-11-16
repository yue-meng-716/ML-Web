from src.data.data_loader import load_iris_data, save_raw_data
from src.data.data_preprocessor import preprocess_data  # 调用整合后的预处理
from src.models.model_trainer import train_model, save_model
from src.models.model_evaluate import evaluate_model, predict_new
from src.utils.logger import logger
import numpy as np
def run_training_pipeline():
    logger.info("="*50)
    logger.info("开始鸢尾花分类模型训练流程")
    logger.info("="*50)
    try:
        # 1. 加载数据
        X, y, df = load_iris_data()
        save_raw_data(df)
        
        # 2. 数据预处理（已包含数据划分）
        X_train, X_test, y_train, y_test = preprocess_data(X, y)
        
        # 3. 训练模型
        model = train_model(X_train, y_train)
        
        # 4. 评估模型
        evaluate_model(model, X_test, y_test)
        
        # 5. 保存模型
        save_model(model)
        
        # 6. 测试新数据预测
        new_flower = np.array([[5.1, 3.5, 1.4, 0.2]])
        predict_new(model, new_flower)
        
        logger.info("="*50)
        logger.info("训练流程执行完成！")
        logger.info("="*50)
    
    except Exception as e:
        logger.error(f"训练流程执行失败：{str(e)}", exc_info=True)
        raise e

 
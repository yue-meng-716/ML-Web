"""
Flask路由定义 - 鸢尾花分类预测Web应用
"""
from flask import Blueprint, render_template, request, redirect, url_for, flash, current_app  # 新增：current_app（用于获取全局模型）
import numpy as np
from datetime import datetime
from src.utils.logger import logger
from web_predictor import predict_iris  # 仅保留predict_iris（load_model已在app.py中调用）
from web_database import save_prediction, get_recent_predictions

# 创建蓝图（原代码不变）
main_bp = Blueprint('main', __name__)



@main_bp.route('/')
def index():
    """首页 - 显示输入表单"""
    try:
        # 获取最近的预测记录
        recent_predictions = get_recent_predictions(limit=5)
        return render_template('index.html', 
                             recent_predictions=recent_predictions,
                             now=datetime.now())  # 添加now变量
    except Exception as e:
        logger.error(f"加载首页失败: {str(e)}")
        return render_template('index.html', 
                             recent_predictions=[], 
                             now=datetime.now())


@main_bp.route('/predict', methods=['POST'])
def predict():
    """处理预测请求（修改：从current_app获取模型）"""
    try:
        # 获取表单数据（原代码不变）
        sepal_length = float(request.form.get('sepal_length', 0))
        sepal_width = float(request.form.get('sepal_width', 0))
        petal_length = float(request.form.get('petal_length', 0))
        petal_width = float(request.form.get('petal_width', 0))
        
        # 验证输入范围（原代码不变）
        if not (4.0 <= sepal_length <= 8.0):
            flash('萼片长度应在4.0-8.0cm之间', 'error')
            return redirect(url_for('main.index'))
        if not (2.0 <= sepal_width <= 4.5):
            flash('萼片宽度应在2.0-4.5cm之间', 'error')
            return redirect(url_for('main.index'))
        if not (1.0 <= petal_length <= 7.0):
            flash('花瓣长度应在1.0-7.0cm之间', 'error')
            return redirect(url_for('main.index'))
        if not (0.1 <= petal_width <= 2.5):
            flash('花瓣宽度应在0.1-2.5cm之间', 'error')
            return redirect(url_for('main.index'))
        
        # 准备输入数据（原代码不变）
        input_data = np.array([[sepal_length, sepal_width, petal_length, petal_width]])
        
        # 关键修改：从current_app获取已加载的模型（替代原全局变量model）
        model = current_app.config['IRIS_MODEL']
        prediction, confidence, probabilities = predict_iris(model, input_data)
        try:
        # 1. 强制转为浮点数（防止模型返回字符串/None）
            confidence = float(confidence)
        # 2. 限制范围在0~1之间（防止模型返回超范围值，比如1.2/-0.1）
            confidence = max(0.0, min(1.0, confidence))
        except (TypeError, ValueError):
        # 若转换失败（比如confidence是None/字符串），兜底设为0
            confidence = 0.0
        # 保存到数据库（原代码不变）
        save_prediction(
            sepal_length=sepal_length,
            sepal_width=sepal_width,
            petal_length=petal_length,
            petal_width=petal_width,
            prediction=prediction,
            confidence=confidence
        )
        
        logger.info(f"预测完成: {prediction}, 置信度: {confidence:.2%}")
        
        # 渲染结果页面，传入now变量
        return render_template('result.html',
                             sepal_length=sepal_length,
                             sepal_width=sepal_width,
                             petal_length=petal_length,
                             petal_width=petal_width,
                             prediction=prediction,
                             confidence=f"{confidence:.1%}",
                             probabilities=probabilities,
                             now=datetime.now())  # 添加now变量
    
    except ValueError as e:
        flash('请输入有效的数字', 'error')
        return redirect(url_for('main.index'))
    except Exception as e:
        logger.error(f"预测过程中出错: {str(e)}")
        flash(f'预测失败: {str(e)}', 'error')
        return redirect(url_for('main.index'))

@main_bp.route('/history')
def history():
    """查看预测历史"""
    try:
        predictions = get_recent_predictions(limit=20)
        return render_template('history.html', 
                             predictions=predictions,
                             now=datetime.now())
    except Exception as e:
        logger.error(f"获取历史记录失败: {str(e)}")
        flash('获取历史记录失败', 'error')
        return redirect(url_for('main.index'))

@main_bp.route('/about')
def about():
    """关于页面"""
    return render_template('about.html', now=datetime.now())
import logging
import os
from datetime import datetime  # 🔥 新增：导入时间戳模块

from .config import load_config

# 实例化
config = load_config()

def setup_logger():
    # 配置
    log_file = config["logging"]["log_file"]
    log_level = config["logging"]["log_level"]
    
    # 🔥 新增：生成时间戳（精确到秒，确保每次运行日志文件唯一）
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    # 🔥 新增：替换日志文件名，添加时间戳（例如：run_20251112_193025.log）
    log_file = log_file.replace(".log", f"_{timestamp}.log")
    
    # 创建目录
    print(f"日志文件路径：{os.path.abspath(log_file)}")  # 保留你的调试代码，路径会自动显示带时间戳的文件
    os.makedirs(os.path.dirname(log_file), exist_ok=True)
    
    # 配置格式
    logging.basicConfig(
        level=getattr(logging, log_level),
        format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
        handlers=[
            logging.FileHandler(log_file, encoding='utf-8'),  # 保留你的编码配置
            logging.StreamHandler()  # 保留控制台输出
        ]
    )
    return logging.getLogger(__name__)

logger = setup_logger()


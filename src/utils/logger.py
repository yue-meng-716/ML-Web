import logging
import os
import logging
import os
from datetime import datetime  # 🔥 新增：导入时间戳模块

from .config import load_config

# 实例化配置
config = load_config()

def setup_logger():
    # 1. 读取配置项
    log_file = config["logging"]["log_file"]
    log_level = config["logging"]["log_level"]
    
    # 2. 生成带时间戳的唯一日志文件名
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    log_file = log_file.replace(".log", f"_{timestamp}.log")  # 拼接时间戳
    
    # 3. 确保日志目录存在（避免写入失败）
    log_dir = os.path.dirname(log_file)
    os.makedirs(log_dir, exist_ok=True)
    
    # 4. 配置日志格式与输出方式
    logging.basicConfig(
        level=getattr(logging, log_level.upper()),  # 转大写适配logging的级别常量（如INFO/DEBUG）
        format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
        handlers=[
            logging.FileHandler(log_file, encoding='utf-8'),  # 写入日志文件（UTF-8编码）
            logging.StreamHandler()  # 同时输出到控制台
        ]
    )
    
    # 5. 获取配置好的logger实例（此时logger已初始化）
    logger = logging.getLogger(__name__)
    # 输出日志文件路径（现在调用logger不会报错了）
    logger.info(f"日志文件路径：{os.path.abspath(log_file)}")
    
    return logger

# 初始化logger，供其他模块直接导入使用
logger = setup_logger()

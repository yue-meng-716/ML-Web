import logging
import os
from datetime import datetime  # 🔥 新增：导入时间戳模块

from .config import load_config

# 实例化配置
config = load_config()

def setup_logger():
    # 1. 读取配置项（保留原有逻辑）
    log_file_from_config = config["logging"]["log_file"]  # 🔥 修改：变量名区分，避免覆盖
    log_level = config["logging"]["log_level"]

    # 🔥 新增：获取项目根目录（兼容本地/容器环境）
    # （logger.py 路径：src/utils/logger.py → 上级目录是 src/ → 再上级是项目根目录）
    project_root = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    
    # 🔥 修改：动态生成日志文件路径（本地/容器自动适配）
    # 本地：项目根目录 + config里的log_file路径
    # 容器：/app + config里的log_file路径（因为容器工作目录是/app）
    log_file = os.path.join(project_root, log_file_from_config)
    
    # 2. 生成带时间戳的唯一日志文件名（保留原有逻辑）
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    log_file = log_file.replace(".log", f"_{timestamp}.log")  # 拼接时间戳
    
    # 3. 确保日志目录存在（避免写入失败）（路径已动态适配）
    log_dir = os.path.dirname(log_file)
    os.makedirs(log_dir, exist_ok=True)
    
    # 4. 配置日志格式与输出方式（保留原有逻辑）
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
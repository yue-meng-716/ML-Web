from src.pipeline.training_pipeline import run_training_pipeline
import os
from src.utils.logger import logger
# 1. 获取当前脚本（如 main.py）的绝对路径
current_script_path = os.path.abspath(__file__)
logger.info(f"当前脚本绝对路径：{current_script_path}")

# 2. 推导 `iris_classification` 目录的路径
# 👉 重点：根据 `current_script_path` 与 `iris_classification` 的层级关系，调整 `os.path.dirname` 的调用次数
# 示例：如果 main.py 直接在 `iris_classification` 目录下，只需调用 1 次 `dirname`
iris_classification_dir = os.path.dirname(current_script_path)

os.chdir(iris_classification_dir)
#一键跑通
if __name__=="__main__":
    run_training_pipeline()
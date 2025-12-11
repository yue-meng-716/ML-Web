import yaml
import os

def load_config(config_path: str = None) -> dict: # type: ignore
    """加载yaml配置文件（动态自动定位项目根目录的config.yaml）"""
    # 1. 若未传入路径，自动计算根目录下的config.yaml路径
    if config_path is None:
                                # 拿到当前文件所在目录（即src/utils）
        current_file_dir = os.path.dirname(__file__)
        # 从src/utils向上跳2级目录，到达项目根目录（iris_classification）
        project_root_dir = os.path.abspath(os.path.join(current_file_dir, "../../"))
        # 拼接根目录与config.yaml，得到绝对路径
        config_path = os.path.join(project_root_dir, "config.yaml")
    if not os.path.exists(config_path):
        raise FileNotFoundError(f"配置文件不存在：{config_path}（请确认config.yaml在项目根目录）")
    # 3. 加载并返回配置（字典格式）
    with open(config_path, "r", encoding="utf-8") as f:
        config = yaml.safe_load(f)
    return config

load_config()
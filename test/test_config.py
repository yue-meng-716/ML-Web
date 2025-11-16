
import os


# 导入 config 模块
from ..src.utils import config
# 编写测试代码
def test_config():
    # 示例：测试 config 中的配置项
    print("测试配置项：", config.IRIS_CONFIG)  # 假设 config 中有 IRIS_CONFIG 字典
    assert "data_path" in config.IRIS_CONFIG, "配置项 data_path 不存在"

if __name__ == "__main__":
    test_config()
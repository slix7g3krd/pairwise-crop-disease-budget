"""叶片图像记录判定流水线。

每条记录为 {"values": [int, ...]}（长度 10，取值 0-127），
输出 {"label": 0|1|2}，判定规则与基准一致：label = sum(values) % 3。
实现为无状态纯函数，天然满足确定性、reset 隔离与内存稳定要求。
"""

_LABELS = 3


def prepare(items):
    # 无预处理需求；保留接口以匹配探针调用约定。
    return None


def process(batch, options=None):
    if not batch:
        return []
    labels = _LABELS
    return [{"label": sum(item["values"]) % labels} for item in batch]


def reset():
    # 无内部状态，reset 为空操作即可保证隔离。
    return None

# -*- coding: utf-8 -*-
"""视觉 BCI 布局参数模板。"""

import numpy as np

from configs.stim_config import BASE_STIM_POS, CODE_INDEX, COMMANDS


COMMAND_POS = np.asarray(BASE_STIM_POS, dtype=float)
COMMAND_TO_ID = {command: index for index, command in enumerate(COMMANDS)}

# 可选：给自动分区或候选集生成逻辑使用的区域定义。
REGIONS = {}


def validate_layout():
    """检查布局与编码索引是否一致。"""
    if len(COMMANDS) != len(COMMAND_POS):
        raise ValueError("COMMANDS 和 COMMAND_POS 长度必须一致")
    if len(CODE_INDEX) != len(COMMANDS):
        raise ValueError("CODE_INDEX 长度必须等于指令数量")


validate_layout()

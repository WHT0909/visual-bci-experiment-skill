# -*- coding: utf-8 -*-
"""视觉 BCI 刺激端参数模板。"""

import numpy as np


# =============================================================================
# 显示器和窗口参数
# =============================================================================

MONITOR_NAME = "primary_monitor"
MONITOR_WIDTH_CM = 59.6  # 待确认：显示器物理宽度，单位 cm
MONITOR_DISTANCE_CM = 60  # 待确认：被试到屏幕距离，单位 cm
DESIGN_WIN_SIZE = np.array([1920, 1080])
WIN_SIZE = np.array([1920, 1080])  # 待确认：实际刺激窗口分辨率
SCREEN_ID = 0
FULL_SCREEN = False
SCREEN_REFRESH_RATE = 120  # 待确认：必须与真实刷新率一致


# =============================================================================
# 实验时序参数
# =============================================================================

DISPLAY_TIME = 1.0
INDEX_TIME = 0.5
REST_TIME = 0.1
STIM_TIME = 0.5
RESPONSE_TIME = 0.8
N_REPETITIONS = 1
N_BLOCKS = 1


# =============================================================================
# 标签和通信参数
# =============================================================================

N_COMMANDS = 45
N_CODES = 10
STIM_LABELS = list(range(1, N_COMMANDS + 1))
CODE_LABELS = list(range(1, N_CODES + 1))

PORT_ADDR = None  # 待确认：如 COM33；无 trigger 盒时设为 None
DEVICE_TYPE = "NeuroScan"
LSL_SOURCE_ID = "meta_online_worker"
CANDIDATE_LSL_SOURCE_ID = "meta_candidate_targets"
ONLINE_FEEDBACK_TIMEOUT = 10.0
ONLINE_KEYBOARD_INPUT = False


# =============================================================================
# 视觉显示参数
# =============================================================================

BACKGROUND_COLOR = np.array([-1.0, -1.0, -1.0])
MENU_BACKGROUND_COLOR = np.array([-1.0, -1.0, -1.0])
BASE_STIM_SIZE = np.array([120, 80])
STIM_COLOR = [1, 1, 1]
TEXT_COLOR = [1, 1, 1]
STIM_OPACITY = 1.0


# =============================================================================
# SSVEP 编码参数
# =============================================================================

PURE_FREQS = 8.0 + 0.2 * np.arange(N_COMMANDS)
PURE_PHASES = (0.35 * np.arange(N_COMMANDS)) % 2
BASE_CODE_FREQS = 8.0 + 0.5 * np.arange(N_CODES)
BASE_CODE_PHASES = (0.35 * np.arange(N_CODES)) % 2


# =============================================================================
# 默认键盘布局
# =============================================================================

LEFT_COMMANDS = ["Pause", "CN/EN", "Caps", "?", ".", ","]
RIGHT_COMMANDS = ["Back", "Space", "Enter", "7", "8", "9"]
BOTTOM_ROWS = [
    list("QWERTYUIOP") + ["0"],
    list("ASDFGHJKL") + ["1", "2"],
    list("ZXCVBNM") + ["3", "4", "5", "6"],
]


def build_command_layout():
    """生成默认 45 指令布局。

    Returns:
        tuple[list[str], numpy.ndarray]: 指令列表和中心坐标数组。
    """
    commands = []
    positions = []
    side_y = [430, 320, 210, 100, -10, -120]
    for text, y in zip(LEFT_COMMANDS, side_y):
        commands.append(text)
        positions.append([-860, y])
    for text, y in zip(RIGHT_COMMANDS, side_y):
        commands.append(text)
        positions.append([860, y])

    bottom_x = [-800, -640, -480, -320, -160, 0, 160, 320, 480, 640, 800]
    for y, row in zip([-270, -380, -490], BOTTOM_ROWS):
        for text, x in zip(row, bottom_x):
            commands.append(text)
            positions.append([x, y])
    return commands, np.asarray(positions, dtype=float)


COMMANDS, BASE_STIM_POS = build_command_layout()
CODE_INDEX = np.arange(len(COMMANDS)) % N_CODES
CODE_FREQS = BASE_CODE_FREQS[CODE_INDEX]
CODE_PHASES = BASE_CODE_PHASES[CODE_INDEX]
OFFLINE_TRAINING_COMMANDS = COMMANDS[:N_CODES]

CANDIDATE_HALF_WIDTH = 160.0
CANDIDATE_HALF_HEIGHT = 150.0
MAX_CANDIDATES = 9

AUTO_DEMO_SEQUENCE = ["H", "I", ",", "Space", "B", "C", "I"]
AUTO_DEMO_KEYBOARD_INPUT = False
AUTO_REGION_ONLINE_SEQUENCE = ["H", "I", ",", "2", "0", "2", "6"]

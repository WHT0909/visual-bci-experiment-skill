# -*- coding: utf-8 -*-
"""离线 SSVEP 解码参数模板。"""

from pathlib import Path


OFFLINE_PARADIGM = "auto_region_10"
MODEL_DIR_NAME = "models"
TRAIN_DATA_DIR = Path("./data")
TRAIN_RUNS = [1]


def build_train_runs_tag(train_runs):
    """生成训练 run 的文件名标记。

    Args:
        train_runs (Sequence[int]): 训练所用的 run 编号。

    Returns:
        str: 例如 ``runs_1-2`` 的字符串。
    """
    return "runs_" + "-".join(str(run) for run in train_runs)


TRAIN_RUNS_TAG = build_train_runs_tag(TRAIN_RUNS)

ORIGINAL_SRATE = 1000
TARGET_SRATE = 250
NOTCH_FREQ = 50.0
NOTCH_Q = 35.0
STIM_INTERVAL = [0.14, 2.14]
PICK_CHANNELS = ["PZ", "PO5", "PO3", "POZ", "PO4", "PO6", "O1", "OZ", "O2"]

ALGORITHMS = ["FBTRCA", "FBTDCA", "FBCCA"]
PRINT_PREDICTION_LABELS = False
N_COMPONENTS = 1
TDCA_PADDING_LEN = 5
TDCA_COMPONENTS = 4
N_HARMONICS = 5
FILTERBANK_WP = [[8, 88], [16, 88], [24, 88], [32, 88], [40, 88]]
FILTERBANK_WS = [[6, 90], [14, 90], [22, 90], [30, 90], [38, 90]]

RUN_CROSS_VALIDATION = True
MODEL_FILE_TEMPLATE = "auto_region_{algorithm}_model_{train_runs_tag}.pkl"
PURE_MODEL_FILE_TEMPLATE = "pure_ssvep_{algorithm}_model_{train_runs_tag}.pkl"

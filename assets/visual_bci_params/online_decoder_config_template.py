# -*- coding: utf-8 -*-
"""在线 SSVEP 解码参数模板。"""


ONLINE_PARADIGM = "auto_region_10"
MOCK_DECODE = True
ONLINE_ALGORITHM = "FBTRCA"

MODEL_DIR_NAME = "models"
MODEL_FILE_TEMPLATE = "auto_region_{algorithm}_model_runs_1.pkl"
PURE_MODEL_FILE_TEMPLATE = "pure_ssvep_{algorithm}_model_runs_1.pkl"

ORIGINAL_SRATE = 1000
TARGET_SRATE = 250
NOTCH_FREQ = 50.0
NOTCH_Q = 35.0
STIM_INTERVAL = [0.14, 2.14]
ONLINE_STIM_LABELS = list(range(1, 256))

DEVICE_ADDRESS = ("127.0.0.1", 1895)
NUM_CHANS = 64
PACKET_SAMPLES = 10
MARKER_CHANNEL = "last"

LSL_SOURCE_ID = "meta_online_worker"
CANDIDATE_LSL_SOURCE_ID = "meta_candidate_targets"
CANDIDATE_STREAM_TIMEOUT = 10.0
WORKER_NAME = "online_feedback_worker"
WORKER_TIMEOUT = 5e-2

ENABLE_KEYBOARD_INPUT = False
PAUSE_OUTPUT_AT_START = True

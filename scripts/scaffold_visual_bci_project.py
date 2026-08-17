#!/usr/bin/env python
"""Scaffold a MetaBCI-style visual BCI SSVEP project.

The generated project is intentionally compact. It gives Codex or a developer
the expected file organization, entry points, config split, and TODO anchors.
It does not copy code from any external example project.
"""

from __future__ import annotations

import argparse
from pathlib import Path
from textwrap import dedent


def write(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(dedent(text).lstrip(), encoding="utf-8")


def touch_package(path: Path) -> None:
    write(path / "__init__.py", '"""Package marker."""\n')


def scaffold(output: Path, name: str, commands: int, codes: int) -> None:
    output.mkdir(parents=True, exist_ok=True)
    for dirname in ["configs", "offline_decoder", "online_decoder", "utils", "scripts", "data", "models", "run_log"]:
        (output / dirname).mkdir(exist_ok=True)
    for package in ["configs", "offline_decoder", "online_decoder", "utils"]:
        touch_package(output / package)

    write(
        output / "README.md",
        f"""
        # {name}

        MetaBCI-based visual BCI SSVEP project scaffold.

        1. Ensure `MetaBCI/` exists in this project root:
           `git clone https://github.com/TBC-TJU/MetaBCI.git MetaBCI`
        2. Fill TODOs in `configs/`.
        3. Run stimulus: `python .\\stim_showcase.py`
        4. Train offline models: `python -m offline_decoder`
        5. Run online decoder: `python -m online_decoder`
        """,
    )

    write(
        output / "configs" / "stim_config.py",
        f"""
        import numpy as np

        N_COMMANDS = {commands}
        N_CODES = {codes}

        DESIGN_WIN_SIZE = np.array([1920, 1080])
        WIN_SIZE = np.array([1920, 1080])
        SCREEN_ID = 0
        FULL_SCREEN = False
        SCREEN_REFRESH_RATE = 120

        MONITOR_NAME = "primary_monitor"
        MONITOR_WIDTH_CM = 59.6
        MONITOR_DISTANCE_CM = 60

        DISPLAY_TIME = 1.0
        INDEX_TIME = 0.5
        REST_TIME = 0.1
        STIM_TIME = 0.5
        RESPONSE_TIME = 0.8
        N_REPETITIONS = 1

        PORT_ADDR = None
        DEVICE_TYPE = "NeuroScan"
        LSL_SOURCE_ID = "meta_online_worker"
        CANDIDATE_LSL_SOURCE_ID = "meta_candidate_targets"
        ONLINE_FEEDBACK_TIMEOUT = 10.0
        ONLINE_KEYBOARD_INPUT = False

        COMMANDS = [f"C{{index + 1}}" for index in range(N_COMMANDS)]
        BASE_STIM_POS = np.column_stack([
            np.linspace(-800, 800, N_COMMANDS),
            np.zeros(N_COMMANDS),
        ]).astype(float)

        PURE_FREQS = 8.0 + 0.2 * np.arange(N_COMMANDS)
        PURE_PHASES = (0.35 * np.arange(N_COMMANDS)) % 2

        CODE_LABELS = list(range(1, N_CODES + 1))
        BASE_CODE_FREQS = 8.0 + 0.5 * np.arange(N_CODES)
        BASE_CODE_PHASES = (0.35 * np.arange(N_CODES)) % 2
        CODE_INDEX = np.arange(N_COMMANDS) % N_CODES
        CODE_FREQS = BASE_CODE_FREQS[CODE_INDEX]
        CODE_PHASES = BASE_CODE_PHASES[CODE_INDEX]

        OFFLINE_TRAINING_COMMANDS = COMMANDS[:N_CODES]
        MAX_CANDIDATES = min(9, N_COMMANDS)
        CANDIDATE_HALF_WIDTH = 160.0
        CANDIDATE_HALF_HEIGHT = 150.0
        """,
    )

    write(
        output / "configs" / "layout_config.py",
        """
        from configs.stim_config import BASE_STIM_POS, CODE_INDEX, COMMANDS

        COMMAND_POS = BASE_STIM_POS
        COMMAND_TO_ID = {command: index for index, command in enumerate(COMMANDS)}
        """,
    )

    write(
        output / "configs" / "offline_decoder_config.py",
        """
        from pathlib import Path

        OFFLINE_PARADIGM = "candidate_codes"
        MODEL_DIR_NAME = "models"
        TRAIN_DATA_DIR = Path("./data")
        TRAIN_RUNS = [1]

        ORIGINAL_SRATE = 1000
        TARGET_SRATE = 250
        NOTCH_FREQ = 50.0
        NOTCH_Q = 35.0
        STIM_INTERVAL = [0.14, 2.14]
        PICK_CHANNELS = ["PZ", "PO5", "PO3", "POZ", "PO4", "PO6", "O1", "OZ", "O2"]

        ALGORITHMS = ["FBTRCA", "FBTDCA", "FBCCA"]
        N_COMPONENTS = 1
        TDCA_PADDING_LEN = 5
        TDCA_COMPONENTS = 4
        N_HARMONICS = 5
        FILTERBANK_WP = [[8, 88], [16, 88], [24, 88], [32, 88], [40, 88]]
        FILTERBANK_WS = [[6, 90], [14, 90], [22, 90], [30, 90], [38, 90]]
        RUN_CROSS_VALIDATION = True
        """,
    )

    write(
        output / "configs" / "online_decoder_config.py",
        """
        ONLINE_PARADIGM = "candidate_codes"
        MOCK_DECODE = True
        ONLINE_ALGORITHM = "FBTRCA"
        MODEL_DIR_NAME = "models"
        MODEL_FILE_TEMPLATE = "candidate_codes_{algorithm}_model_runs_1.pkl"

        ORIGINAL_SRATE = 1000
        TARGET_SRATE = 250
        NOTCH_FREQ = 50.0
        NOTCH_Q = 35.0
        STIM_INTERVAL = [0.14, 2.14]
        ONLINE_STIM_LABELS = list(range(1, 256))

        DEVICE_ADDRESS = ("127.0.0.1", 1895)
        NUM_CHANS = 64
        LSL_SOURCE_ID = "meta_online_worker"
        CANDIDATE_LSL_SOURCE_ID = "meta_candidate_targets"
        CANDIDATE_STREAM_TIMEOUT = 10.0
        ENABLE_KEYBOARD_INPUT = False
        PAUSE_OUTPUT_AT_START = True
        WORKER_NAME = "online_feedback_worker"
        WORKER_TIMEOUT = 5e-2
        """,
    )

    write(
        output / "stim_showcase.py",
        """
        from pathlib import Path
        import sys

        ROOT = Path(__file__).resolve().parent
        METABCI_ROOT = ROOT / "MetaBCI"
        if str(METABCI_ROOT) not in sys.path:
            sys.path.insert(0, str(METABCI_ROOT))

        from metabci.brainstim.framework import Experiment
        from metabci.brainstim.paradigm import SSVEP

        from configs.stim_config import *


        def main():
            # TODO: create PsychoPy monitor, MetaBCI Experiment, SSVEP objects,
            # offline/online paradigm callables, and register menu entries.
            raise NotImplementedError("Fill stimulus paradigms using the skill reference.")


        if __name__ == "__main__":
            main()
        """,
    )

    write(output / "offline_decoder" / "__main__.py", """
        from configs.offline_decoder_config import OFFLINE_PARADIGM, RUN_CROSS_VALIDATION
        from offline_decoder.paradigms import load_paradigm_config
        from offline_decoder.runner import run_offline_decoding

        def main():
            config = load_paradigm_config(OFFLINE_PARADIGM)
            run_offline_decoding(config, run_cross_validation=RUN_CROSS_VALIDATION)

        if __name__ == "__main__":
            main()
        """)

    write(output / "offline_decoder" / "paradigms.py", """
        from dataclasses import dataclass
        from pathlib import Path

        import numpy as np

        ROOT = Path(__file__).resolve().parents[1]


        @dataclass(frozen=True)
        class OfflineDecoderConfig:
            paradigm: str
            model_dir: Path
            train_data_dir: Path
            train_runs: list
            stim_labels: list
            pick_channels: list
            code_freqs: np.ndarray
            code_phases: np.ndarray
            metadata: dict


        def _resolve_path(path):
            path = Path(path)
            return path if path.is_absolute() else ROOT / path


        def load_paradigm_config(paradigm):
            from configs import offline_decoder_config as cfg
            from configs.stim_config import (
                BASE_CODE_FREQS,
                BASE_CODE_PHASES,
                CODE_INDEX,
                CODE_LABELS,
                COMMANDS,
            )

            return OfflineDecoderConfig(
                paradigm=paradigm,
                model_dir=ROOT / cfg.MODEL_DIR_NAME,
                train_data_dir=_resolve_path(cfg.TRAIN_DATA_DIR),
                train_runs=list(cfg.TRAIN_RUNS),
                stim_labels=list(CODE_LABELS),
                pick_channels=list(cfg.PICK_CHANNELS),
                code_freqs=np.asarray(BASE_CODE_FREQS, dtype=float),
                code_phases=np.asarray(BASE_CODE_PHASES, dtype=float),
                metadata={"commands": COMMANDS, "code_index": CODE_INDEX},
            )
        """)

    write(output / "offline_decoder" / "runner.py", """
        def run_offline_decoding(config, run_cross_validation=True):
            # TODO: read BDF epochs with MNE, train MetaBCI FBTRCA/FBTDCA/FBCCA,
            # cross-validate, and save payloads to config.model_dir.
            raise NotImplementedError("Implement offline decoder runner.")
        """)

    write(output / "online_decoder" / "__main__.py", """
        from configs.online_decoder_config import ONLINE_PARADIGM
        from online_decoder.paradigms import load_online_config
        from online_decoder.runner import run_online_decoding

        def main():
            run_online_decoding(load_online_config(ONLINE_PARADIGM))

        if __name__ == "__main__":
            main()
        """)

    write(output / "online_decoder" / "paradigms.py", """
        from dataclasses import dataclass
        from pathlib import Path

        ROOT = Path(__file__).resolve().parents[1]


        @dataclass(frozen=True)
        class OnlineDecoderConfig:
            paradigm: str
            mock_decode: bool
            model_path: Path
            use_candidate_stream: bool
            device_address: tuple
            num_chans: int
            lsl_source_id: str
            candidate_lsl_source_id: str
            candidate_stream_timeout: float


        def load_online_config(paradigm):
            from configs import online_decoder_config as cfg

            algorithm = cfg.ONLINE_ALGORITHM.upper()
            model_path = ROOT / cfg.MODEL_DIR_NAME / cfg.MODEL_FILE_TEMPLATE.format(
                algorithm=algorithm.lower(),
            )
            return OnlineDecoderConfig(
                paradigm=paradigm,
                mock_decode=cfg.MOCK_DECODE,
                model_path=model_path,
                use_candidate_stream=True,
                device_address=tuple(cfg.DEVICE_ADDRESS),
                num_chans=cfg.NUM_CHANS,
                lsl_source_id=cfg.LSL_SOURCE_ID,
                candidate_lsl_source_id=cfg.CANDIDATE_LSL_SOURCE_ID,
                candidate_stream_timeout=cfg.CANDIDATE_STREAM_TIMEOUT,
            )
        """)

    write(output / "online_decoder" / "runner.py", """
        def run_online_decoding(config):
            # TODO: implement BaseAmplifier TCP wrapper, ProcessWorker,
            # Marker-based epoching, candidate LSL inlet, and feedback LSL outlet.
            raise NotImplementedError("Implement online decoder runner.")
        """)

    write(output / "utils" / "candidate_utils.py", """
        import numpy as np

        def get_candidate_ids_by_point(point, command_positions, half_width, half_height):
            point = np.asarray(point, dtype=float)
            positions = np.asarray(command_positions, dtype=float)
            inside = (
                (np.abs(positions[:, 0] - point[0]) <= half_width)
                & (np.abs(positions[:, 1] - point[1]) <= half_height)
            )
            return [int(index + 1) for index in np.flatnonzero(inside)]
        """)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument("--name", default="visual_bci_project")
    parser.add_argument("--commands", default=45, type=int)
    parser.add_argument("--codes", default=10, type=int)
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    scaffold(args.output, args.name, args.commands, args.codes)
    print(f"Scaffold created at {args.output}")


if __name__ == "__main__":
    main()

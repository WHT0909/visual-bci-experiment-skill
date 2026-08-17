---
name: visual-bci-experiment-skill
description: Build or adapt Python visual BCI experiment projects based on MetaBCI, especially SSVEP stimulus paradigms with PsychoPy UI, offline BDF decoding/training, online TCP EEG decoding, LSL feedback/candidate streams, mock amplifier testing, and reusable configuration-driven project organization. Use when designing visual BCI paradigms, SSVEP keyboards, offline/online decoders, or MetaBCI-based closed-loop experiments.
---

# Visual BCI Experiment Skill

## Core Rule

Build every generated BCI paradigm on MetaBCI. In the target project, first look for a local `MetaBCI/` folder. If it is missing, add setup instructions or run:

```powershell
git clone https://github.com/TBC-TJU/MetaBCI.git MetaBCI
```

Generated code must not depend on any prior example project path. Treat examples only as design patterns.

When a user request cannot be mapped to the exemplar project pattern, inspect MetaBCI's own demos, modules, and APIs first. If MetaBCI also has no relevant reference for the requested paradigm, hardware protocol, or algorithm, tell the user clearly before inventing code.

## Quick Workflow

1. Before designing code, collect the experiment requirements from the user by conversation or by asking for a parameter file. Do not start implementation while the paradigm shape, decoder choice, and essential hardware/timing parameters are unknown.
2. Confirm the user-facing experiment modes: pure SSVEP, reused-code SSVEP with candidates, auto-region candidates, offline collection, online closed loop, and demo/autoplay.
3. Scaffold a project with `scripts/scaffold_visual_bci_project.py` when starting from nothing.
4. Put experiment constants in `configs/`, not in runners. Keep stimulus, layout, offline decoder, and online decoder configs separate.
5. Make the stimulus entry a MetaBCI `Experiment` menu that registers multiple paradigms. Use `metabci.brainstim.framework.Experiment` and `metabci.brainstim.paradigm.SSVEP`.
6. Implement paradigms as reusable callable classes/functions mounted through `experiment.register_paradigm(...)`, following the exemplar style of one main stimulus UI hosting several offline, online, and demo modes.
7. Make offline decoding runnable with `python -m offline_decoder`. It should read BDF files, epoch by trigger labels, train selected SSVEP algorithms, cross-validate, and save model payloads under `models/`.
8. Make online decoding runnable with `python -m online_decoder`. It should connect to a TCP EEG source through a MetaBCI `BaseAmplifier`, segment trials with `Marker`, run a `ProcessWorker`, and send feedback through LSL.
9. Add a mock EEG TCP server for local closed-loop testing without real hardware.
10. Document exact run order for offline collection, offline training, mock online testing, and real online use.

## Required Intake

Ask for these inputs before formal program design. Accept answers in chat, JSON/YAML/TOML/Python config, or by pointing to an existing `configs/` folder.

- Paradigm form: SSVEP, P300, hybrid; offline only, online only, or offline + online closed loop; pure full-class coding or reused-code candidate decoding; auto-region or other user-specified candidate source.
- Visual layout: checkerboard/grid/keyboard/ring/custom UI; number of stimulus blocks; command labels; command positions or layout rule; stimulus block size, colors, text, and feedback display area.
- Timing: display/preparation time, cue/index time, rest time, flicker/stimulus time, response/feedback time, repetitions per block, number of blocks, trial order, and demo/autoplay sequence if needed.
- Display hardware: monitor resolution, physical width, viewing distance, screen id, fullscreen/windowed mode, refresh rate, and design coordinate resolution.
- Trigger and acquisition: trigger port, device type, amplifier model, sampling rate, channel count, channel names/order, marker channel convention, TCP address/port or SDK/API source.
- Decoder design: algorithms such as FBTRCA, FBTDCA, FBCCA, TRCA/TDCA/CCA variants or other user-specified methods; filterbank settings; harmonics; train/test runs; selected channels; epoch interval; original and target sampling rates.
- Online communication: feedback LSL source id, candidate LSL source id, candidate packet width, feedback timeout, candidate timeout, mock decode policy, and keyboard-input owner.
- Optional modules explicitly requested by the user: extra sensors, custom candidate generators, custom keyboard/control outputs, or nonstandard amplifier adapters.

If the user does not know a value, choose a conservative placeholder in config and mark it clearly as a TODO. For hardware-specific values such as amplifier packet format, trigger protocol, and channel order, ask rather than guessing.

## Project Shape

Prefer this layout:

```text
stim_showcase.py
configs/
  stim_config.py
  layout_config.py
  offline_decoder_config.py
  online_decoder_config.py
offline_decoder/
  __main__.py
  paradigms.py
  runner.py
online_decoder/
  __main__.py
  paradigms.py
  runner.py
utils/
  decoder_utils.py
  stimulus_utils.py
  timing_utils.py
  trigger_utils.py
  candidate_utils.py
  command_utils.py
  keyboard_utils.py
  run_logger.py
scripts/
  check_bdf_stim_response.py
  plot_ssvep_waveform_spectrum.py
data/
models/
run_log/
MetaBCI/
```

Read [references/project-pattern.md](references/project-pattern.md) before implementing or modifying a full project. It captures the reusable architecture, data flow, config conventions, and validation checklist.

## Implementation Guidance

- Use configuration-driven variants. A new paradigm should usually add a loader in `offline_decoder/paradigms.py` or `online_decoder/paradigms.py`, not fork the whole runner.
- Mirror the exemplar's modular style: keep `stim_showcase.py` as the orchestration/menu entry; keep reusable stimulus drawing/timing/trigger/candidate/keyboard/logging functions under `utils/`; keep offline and online decoder packages independently runnable with `__main__.py`.
- Do not collapse multiple modes into separate unrelated scripts. Mount them on the main stimulus interface with clear names such as `Pure SSVEP Offline`, `Pure SSVEP Online`, `SSVEP + Auto Region Offline`, `SSVEP + Auto Region Online`, and `Demo Autoplay` when applicable.
- For requirements not represented by the exemplar, prefer existing MetaBCI implementations and demos before writing a new approach. If neither the exemplar nor MetaBCI covers the request, pause and explain the gap to the user.
- Keep trigger labels explicit. Pure SSVEP usually maps commands to `1..N`; reused-code candidate paradigms usually train `1..K` code labels while online feedback still returns final command ids `1..N`.
- Keep candidate packets fixed-width for LSL: `[trial_index, candidate_count, candidate_id_1, ..., padding_0]`.
- Keep stimulus and decoder LSL IDs mirrored between `configs/stim_config.py` and `configs/online_decoder_config.py`.
- Save model payloads with enough metadata to decode later: algorithm model(s), selected channel indices, channel names, sampling rates, train runs, labels, code frequencies, phases, command list, command positions, and reused-code index mapping.
- In online mode, prefer one owner for real keyboard input. Usually the stimulus process displays and executes final commands, while the decoder only returns ids.
- Include `MOCK_DECODE` or a mock TCP server path for communication testing. Make it visibly separate from real decoding.

## Scaffolding

For a new project, run the bundled script from the skill folder:

```powershell
python scripts/scaffold_visual_bci_project.py --output D:\path\new_project --name my_ssvep_project --commands 45 --codes 10
```

Then fill in the generated TODOs. The scaffold intentionally leaves algorithm internals compact; use MetaBCI imports and the reference pattern to finish project-specific logic.

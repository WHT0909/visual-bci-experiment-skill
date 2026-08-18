---
name: visual-bci-experiment-skill
description: Build or adapt Python visual BCI experiment projects based on MetaBCI, especially SSVEP stimulus paradigms with PsychoPy UI, offline BDF decoding/training, online TCP EEG decoding, LSL feedback/candidate streams, mock amplifier testing, and reusable configuration-driven project organization. Use when designing visual BCI paradigms, SSVEP keyboards, offline/online decoders, or MetaBCI-based closed-loop experiments. Always begin by asking the user to confirm stimulus interface, timing, display, acquisition hardware, amplifier, trigger, and decoder parameters before proposing a design or writing code.
---

# Visual BCI Experiment Skill

## Core Rule

Build every generated BCI paradigm on MetaBCI. In the target project, first look for a local `MetaBCI/` folder. If it is missing, add setup instructions or run:

```powershell
git clone https://github.com/TBC-TJU/MetaBCI.git MetaBCI
```

Generated code must not depend on any prior example project path. Treat examples only as design patterns.

When a user request cannot be mapped to the exemplar project pattern, inspect MetaBCI's own demos, modules, and APIs first. If MetaBCI also has no relevant reference for the requested paradigm, hardware protocol, or algorithm, tell the user clearly before inventing code.

## Hard Stop

Do not start stimulus design, decoder design, project scaffolding, or code generation until the required intake has been confirmed through dialogue.

If the user's message does not already include a filled parameter template or explicit answers for the critical items, the first response must be a parameter-confirmation question list. Stop after asking; wait for the user's answers. Do not choose a default layout, stimulus count, timing plan, display setting, amplifier model, trigger protocol, or decoder architecture on the user's behalf.

Defaults may be used only after the user says they do not know a noncritical value. Hardware-specific values and visual-interface requirements are critical and must be confirmed.

## First Response Template

When any critical parameter is missing, ask in the user's language and stop. Use this pattern:

```text
Before I design or write code, I need to confirm several critical parameters:
1. Stimulus interface: layout type, target/stimulus count, command labels, positions or layout rule.
2. Experiment modes: offline collection, online closed loop, or both; which modes should be mounted on the main menu.
3. Timing: cue, rest, stimulation, feedback, repetitions, and block count.
4. Display: resolution, physical width, viewing distance, screen id, fullscreen/windowed mode, and real refresh rate.
5. Acquisition: amplifier model, sampling rate, channel count, channel order, trigger port/protocol, and marker rule.
6. Decoder: algorithms, channels, epoch interval, filterbank/harmonics, and which values may use defaults.
7. Online communication: TCP address and packet format, feedback LSL, candidate LSL, mock decode, and keyboard-input owner.

Please answer these items directly. For noncritical decoder values you do not know, you may say "use defaults". I will start design only after these critical parameters are confirmed.
```

After sending this kind of question list, do not continue with implementation in the same turn.

## Quick Workflow

1. Ask the required intake questions in chat, or ask the user to fill/provide a parameter template. Do not continue until the user answers.
2. Confirm the user-facing experiment modes: pure SSVEP, reused-code SSVEP with candidates, auto-region candidates, offline collection, online closed loop, and demo/autoplay.
3. Confirm the visual interface: layout type, number of stimulus blocks, command labels, positions/layout rule, stimulus size/color/text, feedback area, and cue behavior.
4. Confirm hardware and acquisition: display parameters, amplifier model, sampling rate, channel order, trigger/marker protocol, and online data source.
5. Confirm decoder choices and defaults: algorithms, channels, filterbank, epoch interval, model naming, mock decode policy, and LSL/TCP IDs.
6. Scaffold a project with `scripts/scaffold_visual_bci_project.py` when starting from nothing.
7. Put experiment constants in `configs/`, not in runners. Keep stimulus, layout, offline decoder, and online decoder configs separate.
8. Make the stimulus entry a MetaBCI `Experiment` menu that registers multiple paradigms. Use `metabci.brainstim.framework.Experiment` and `metabci.brainstim.paradigm.SSVEP`.
9. Implement paradigms as reusable callable classes/functions mounted through `experiment.register_paradigm(...)`, following the exemplar style of one main stimulus UI hosting several offline, online, and demo modes.
10. Make offline decoding runnable with `python -m offline_decoder`; make online decoding runnable with `python -m online_decoder`; add mock EEG testing where useful.

## Required Intake

Ask for these inputs before formal program design. Keep the exchange conversational and ask only for the missing pieces. If many critical items are missing, ask a compact checklist and wait.

For a fillable template, use `assets/visual_bci_params/intake_template.md`. The Python config examples in `assets/visual_bci_params/` are reference templates only; they do not replace the confirmation dialogue.

- Paradigm form: SSVEP, P300, hybrid; offline only, online only, or offline + online closed loop; pure full-class coding or reused-code candidate decoding; auto-region or other user-specified candidate source.
- Visual layout: checkerboard/grid/keyboard/ring/custom UI; number of stimulus blocks; command labels; command positions or layout rule; stimulus block size, colors, text, feedback display area, and whether the main screen should be stimulus-only or include helper panels.
- Encoding design: frequency set, phase set, spatial coding rule, code reuse mapping, target numbering, cue highlighting rule, and whether encoding should follow a paper or be customized.
- Timing: display/preparation time, cue/index time, rest time, flicker/stimulus time, response/feedback time, repetitions per block, number of blocks, trial order, and demo/autoplay sequence if needed.
- Display hardware: monitor resolution, physical width, viewing distance, screen id, fullscreen/windowed mode, refresh rate, and design coordinate resolution.
- Trigger and acquisition: trigger port, device type, amplifier model, sampling rate, channel count, channel names/order, marker channel convention, TCP address/port or SDK/API source.
- Decoder design: algorithms such as FBTRCA, FBTDCA, FBCCA, TRCA/TDCA/CCA variants or other user-specified methods; filterbank settings; harmonics; train/test runs; selected channels; epoch interval; original and target sampling rates.
- Online communication: feedback LSL source id, candidate LSL source id, candidate packet width, feedback timeout, candidate timeout, mock decode policy, and keyboard-input owner.
- Optional modules explicitly requested by the user: extra sensors, custom candidate generators, custom keyboard/control outputs, or nonstandard amplifier adapters.

If the user does not know a value, choose a conservative placeholder in config and mark it clearly as a TODO only after the user confirms that a placeholder is acceptable. For hardware-specific values such as amplifier packet format, trigger protocol, display refresh rate, and channel order, ask rather than guessing. If the user prefers to work interactively, ask the missing questions in chat instead of asking them to prepare a file.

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

Use [references/intake-template.md](references/intake-template.md) when a fuller questionnaire is useful.

## Implementation Guidance

- Use configuration-driven variants. A new paradigm should usually add a loader in `offline_decoder/paradigms.py` or `online_decoder/paradigms.py`, not fork the whole runner.
- Mirror the exemplar's modular style: keep `stim_showcase.py` as the orchestration/menu entry; keep reusable stimulus drawing/timing/trigger/candidate/keyboard/logging functions under `utils/`; keep offline and online decoder packages independently runnable with `__main__.py`.
- Do not collapse multiple modes into separate unrelated scripts. Mount them on the main stimulus interface with clear names such as `Pure SSVEP Offline`, `Pure SSVEP Online`, `SSVEP + Auto Region Offline`, `SSVEP + Auto Region Online`, and `Demo Autoplay` when applicable.
- For requirements not represented by the exemplar, prefer existing MetaBCI implementations and demos before writing a new approach. If neither the exemplar nor MetaBCI covers the request, pause and explain the gap to the user.
- Write all generated comments, docstrings, and README files in Chinese. Use Google-style docstrings for Python functions and classes.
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

Then finish the generated TODOs through normal conversation-driven development. The scaffold intentionally leaves algorithm internals compact; use MetaBCI imports and the reference pattern to finish project-specific logic.

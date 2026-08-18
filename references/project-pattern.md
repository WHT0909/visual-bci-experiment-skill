# MetaBCI Visual BCI Project Pattern

## Table of Contents

- Architecture
- Pre-design intake
- Reference priority
- MetaBCI dependency
- Stimulus process
- Offline decoder process
- Online decoder process
- Candidate paradigms
- Mock testing
- Configuration checklist
- Validation checklist

## Architecture

Use a three-process mental model:

```text
stimulus process
  sends trigger labels
  sends candidate LSL packets when the paradigm uses candidates
  receives decoder feedback LSL ids

online decoder process
  receives TCP EEG packets
  segments trials with MetaBCI Marker
  receives candidate LSL packets when needed
  sends feedback LSL ids

EEG source
  real amplifier/forwarder or mock TCP server
```

Keep offline training as a separate command so data collection, training, and online operation are not tangled.

## Dialogue Gate

The first assistant response after invoking this skill must be a parameter-confirmation dialogue. Ask about the visual interface, stimulus count/layout, timing, display, amplifier/acquisition, trigger protocol, decoder, and online communication. Then wait for the user's answers.

If the user provides a Python/config file, treat it as a draft only: summarize the values back to the user and explicitly ask them to confirm or correct the parameters before implementation. Never treat a file as permission to skip the confirmation dialogue.

## Pre-design Intake

Before writing the formal program, collect enough parameters through conversation to make the generated project runnable and faithful to the intended experiment. A parameter file may accelerate collection, but it does not replace the confirmation dialogue. If the user is modifying an existing project, inspect its current `configs/` folder first, summarize what was found, and ask only for missing or ambiguous values.

Minimum questions:

1. What paradigm should be built: SSVEP/P300/hybrid, offline/online/both, pure full-class decoding or reused-code candidate decoding?
2. What should the main stimulus interface look like: checkerboard, grid, keyboard, ring, or custom; how many stimulus blocks; command labels; command positions or layout rule; stimulus block size; colors; text; feedback display area; and whether there is only one mounted paradigm or a multi-mode menu?
3. How should frequency, phase, and optional spatial encoding be assigned: frequency range and step, phase range and step, code reuse mapping, target numbering, cue behavior, and paper-derived versus customized parameters?
4. What timing is required: display/preparation, cue/index, rest, stimulus/flicker, feedback, repetitions, block count, and trial sequence?
5. What display hardware is used: resolution, physical width, viewing distance, screen id, fullscreen mode, refresh rate, and design coordinate size?
6. What acquisition hardware is used: amplifier model, trigger device/port, sampling rate, channel count, channel names/order, marker channel convention, and online data source protocol?
7. What decoder should be used: FBTRCA, FBTDCA, FBCCA, CCA/TRCA/TDCA variants, deep learning, or another user-provided algorithm; what channels, filterbank, harmonics, and epoch interval?
8. What online communication is needed: TCP address, feedback LSL id, candidate LSL id, timeouts, keyboard-input owner, and mock-test behavior?
9. Are optional modules involved: extra sensors, custom candidate generation, custom output control, nonstandard amplifier protocol, or other region-selection source?

Use conservative TODO placeholders only for non-critical values. For hardware packet format, trigger protocol, channel order, and decoder algorithm choice, ask the user instead of inventing details. When several related values are unknown, ask concise grouped questions in chat and summarize the confirmed design before implementing.

## Reference Priority

Use this priority order when implementing a requested function:

1. Reuse the exemplar project's architecture and coding style when it covers the request: modular Python packages, `configs/`, `utils/`, a single `stim_showcase.py` menu, offline/online decoder packages, LSL/TCP closed-loop communication, and mock testing.
2. If the exemplar does not contain a matching pattern, inspect the local `MetaBCI/` folder or clone `https://github.com/TBC-TJU/MetaBCI.git` and consult its demos, `metabci.brainstim`, `metabci.brainflow`, and `metabci.brainda` modules.
3. If MetaBCI also lacks a reference for the requested paradigm, algorithm, amplifier protocol, or hardware integration, tell the user that no local/MetaBCI reference was found and ask whether to design a new implementation from first principles or adjust the requirement.

## MetaBCI Dependency

At the top of stimulus and decoder runners:

```python
ROOT = Path(__file__).resolve().parents[0]
METABCI_ROOT = ROOT / "MetaBCI"
if str(METABCI_ROOT) not in sys.path:
    sys.path.insert(0, str(METABCI_ROOT))
```

Use:

- `metabci.brainstim.framework.Experiment`
- `metabci.brainstim.paradigm.SSVEP`
- `metabci.brainflow.amplifiers.BaseAmplifier`
- `metabci.brainflow.amplifiers.Marker`
- `metabci.brainflow.workers.ProcessWorker`
- `metabci.brainda.algorithms.decomposition.FBTRCA`, `FBTDCA`, `FBSCCA`
- `metabci.brainda.algorithms.decomposition.base.generate_filterbank`, `generate_cca_references`

If `MetaBCI/` is absent, clone `https://github.com/TBC-TJU/MetaBCI.git` into the target project root or instruct the user to do so.

## Stimulus Process

Make one main entry, commonly `stim_showcase.py`.

The main stimulus entry should mimic the modular exemplar style: it creates one MetaBCI `Experiment`, builds reusable `SSVEP` stimulus objects, then mounts multiple paradigm callables onto the startup menu with `experiment.register_paradigm(...)`. Do not create a pile of unrelated one-off stimulus scripts unless the user explicitly asks for that.

Recommended structure:

1. Enable Windows DPI awareness before creating PsychoPy windows on Windows.
2. Create a PsychoPy `Monitor`.
3. Create a MetaBCI `Experiment`.
4. Build one or more `SSVEP` stimulus objects from config-defined positions, command labels, frequencies, phases, sizes, colors, and timing.
5. Define reusable paradigm callables:
   - offline single-stage SSVEP collection
   - online single-stage SSVEP with feedback
   - demo/autoplay
6. Register named modes with `experiment.register_paradigm(...)`.
7. Run `experiment.run()`.

Offline and online stimulus should share the same flicker stage. Online mode only adds candidate emission, feedback waiting, and optional keyboard execution after flicker.

Important stimulus helpers:

- `make_ssvep_stimulus(win, freqs, phases, SSVEP)`
- `draw_static_interface(...)`
- `draw_demo_interface(...)`
- `draw_for_duration(win, seconds, draw_func)`
- `run_flicker_stage(vs_object, win, fps, port, port_frame, label, target)`
- `open_trigger_port(port_addr, device_type)`

Use design coordinates, then scale by the actual PsychoPy window size. Keep `DESIGN_WIN_SIZE` explicit.

## Offline Decoder Process

Make `offline_decoder/__main__.py` read `OFFLINE_PARADIGM` from `configs/offline_decoder_config.py`, load a dataclass config from `offline_decoder/paradigms.py`, then call `runner.run_offline_decoding(config)`.

The runner should:

1. Build BDF paths from `TRAIN_DATA_DIR` and `TRAIN_RUNS`.
2. Read `Trigger/Status` with MNE.
3. Uppercase channel names and pick configured channels.
4. Epoch by configured trigger labels and `STIM_INTERVAL`.
5. Encode labels to zero-based classes in the order specified by `stim_labels`.
6. Optionally cross-validate using MetaBCI `EnhancedLeaveOneGroupOut`.
7. Train configured algorithms.
8. Save all-model and single-algorithm payloads in `models/`.

Recommended supported algorithms:

- `FBTRCA`
- `FBTDCA`
- `FBCCA` / MetaBCI `FBSCCA`

Common preprocessing:

- Resample from `ORIGINAL_SRATE` to `TARGET_SRATE`.
- Notch filter at `NOTCH_FREQ` with `NOTCH_Q`.
- Demean and standardize each trial.
- Reject non-finite or near-constant trials.

## Online Decoder Process

Make `online_decoder/__main__.py` read `ONLINE_PARADIGM` from `configs/online_decoder_config.py`, load an `OnlineDecoderConfig`, then call `runner.run_online_decoding(config)`.

The runner should:

1. Load the offline model payload.
2. Infer or configure online channel count.
3. Create an amplifier class derived from `BaseAmplifier`.
4. Register a `ProcessWorker` with a MetaBCI `Marker(interval=STIM_INTERVAL, srate=ORIGINAL_SRATE, events=ONLINE_STIM_LABELS)`.
5. Start TCP transfer.

For a DitingBrain-like TCP protocol, document packet assumptions:

- `num_chans` EEG channels plus one marker channel.
- Fixed samples per packet, commonly 10.
- Marker channel is last.
- Raw integers are converted to microvolts using gain and LSB.

Worker variants:

- Candidate worker: waits for candidate LSL stream, decodes only within candidate commands, returns final command id.
- Pure SSVEP worker: decodes directly over all classes, returns final command id.

Feedback LSL should be a one-channel int stream with `source_id = LSL_SOURCE_ID`. Use id `0` for invalid/no-decode feedback.

## Candidate Paradigms

Candidate paradigms reuse fewer SSVEP codes across more commands. For example, 45 commands can reuse 10 codes.

Keep both mappings:

- `COMMANDS`: final visible command names, length `N`.
- `CODE_INDEX`: length `N`, mapping each command to a code index `0..K-1`.

Offline collection should train only `K` labels, using representative targets that cover every code once. Online stimulus still sends final command ids in candidate packets.

Candidate generation modes:

- Auto-region: derive candidates from the prompted command or current UI region.
- Custom source: only add sensor-specific candidate generation when the user explicitly requests it and provides the protocol/coordinate mapping.

Fixed-width LSL packet:

```python
packet = [trial_index, len(candidate_ids)] + candidate_ids
packet += [0] * (MAX_CANDIDATES - len(candidate_ids))
```

When candidates map to duplicate code indices, keep the first candidate per code for score comparison or redesign the code map to avoid duplicates inside the local candidate area.

## Mock Testing

Include a TCP mock EEG server whenever possible.

The mock should:

- Listen on the same address as `DEVICE_ADDRESS`.
- Send packets with the same binary format as the real amplifier wrapper.
- Optionally listen to candidate LSL packets.
- Inject markers when a candidate packet arrives or on a periodic timer.
- Support configurable channel count, sampling rate, packet size, gain, seed, and candidate source id.

Mock decode is only for communication testing. Real experiments must set `MOCK_DECODE = False` and load a trained model.

## Configuration Checklist

Stimulus config:

- `WIN_SIZE`, `DESIGN_WIN_SIZE`, `SCREEN_ID`, `FULL_SCREEN`
- `SCREEN_REFRESH_RATE`
- `PORT_ADDR`, `DEVICE_TYPE`
- `LSL_SOURCE_ID`, `CANDIDATE_LSL_SOURCE_ID`
- command layout, positions, target sizes
- pure SSVEP frequencies/phases
- reused-code frequencies/phases and `CODE_INDEX`
- timing: display, cue, rest, flicker, response
- keyboard input owner
- optional custom sensor or candidate-source protocol, only when requested

Offline config:

- `OFFLINE_PARADIGM`
- `TRAIN_DATA_DIR`, `TRAIN_RUNS`
- `PICK_CHANNELS`
- `STIM_INTERVAL`
- `ORIGINAL_SRATE`, `TARGET_SRATE`
- `ALGORITHMS`
- filterbank passbands/stopbands
- model filename templates

Online config:

- `ONLINE_PARADIGM`
- `MOCK_DECODE`
- `ONLINE_ALGORITHM`
- model filename template
- `DEVICE_ADDRESS`, `NUM_CHANS`
- `ONLINE_STIM_LABELS`
- `LSL_SOURCE_ID`, `CANDIDATE_LSL_SOURCE_ID`
- worker timeout and candidate timeout

## Validation Checklist

Before calling a project done:

1. Confirm imports work after adding local `MetaBCI/` to `sys.path`.
2. Run syntax compilation for generated Python files.
3. Confirm `python -m offline_decoder` has a clear missing-data error when no BDF exists.
4. Confirm `python -m online_decoder` reports missing model or TCP source clearly.
5. Run mock server + online decoder + stimulus when a display and dependencies are available.
6. Check LSL IDs match on both sides.
7. Check trigger labels in BDF with a helper script before training.
8. Verify offline/online sampling rates, channel order, and `STIM_INTERVAL` match.

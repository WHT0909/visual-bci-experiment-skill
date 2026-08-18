# Visual BCI Experiment Intake Template

Use this template to confirm parameters with the user before design or coding. Ask in the user's language. A file can help organize answers, but confirmation must happen through dialogue.

## Critical Items That Must Be Confirmed

1. Stimulus interface: layout type, stimulus count, command labels, positions or layout rule, stimulus size/color/text, feedback area, and cue behavior.
2. Experiment modes: offline collection, online closed loop, both, pure SSVEP, reused-code candidate decoding, auto-region, demo/autoplay, or custom modes.
3. Timing: display/preparation, cue/index, rest, flicker/stimulus, feedback, repetitions, block count, and trial sequence.
4. Display hardware: resolution, physical width, viewing distance, screen id, fullscreen/windowed mode, real refresh rate, and design coordinate size.
5. Acquisition hardware: amplifier model, trigger device/port, sampling rate, channel count, channel names/order, marker channel convention, and online data source protocol.
6. Decoder: algorithms, selected channels, epoch interval, original and target sampling rates, filterbank, harmonics, TDCA padding/components, and model naming.
7. Online communication: TCP address and packet format, feedback LSL source id, candidate LSL source id, timeouts, mock decode behavior, and keyboard-input owner.

## Defaults Allowed After User Confirms

- Common decoder algorithms: `FBTRCA`, `FBTDCA`, `FBCCA`.
- Default SSVEP frequency/phase spacing.
- Default filterbank.
- Default epoch interval such as `[0.14, 2.14]`.
- Default target sampling rate such as `250 Hz`.
- Default LSL source ids.

## Do Not Guess

- Stimulus layout or target count.
- Stimulus timing.
- Real display refresh rate.
- Amplifier model or TCP/SDK data packet format.
- EEG channel order and marker channel position.
- Trigger device and label rules.
- User-specified algorithms or nonstandard hardware.

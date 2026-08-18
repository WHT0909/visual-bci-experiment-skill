# visual-bci-experiment-skill

[中文](README.zh-CN.md) | English

## 1. Project Overview

`visual-bci-experiment-skill` is a Codex skill for generating and adapting MetaBCI-based visual brain-computer interface experiment projects. It focuses on SSVEP stimulus paradigms, offline decoder training, online closed-loop decoding, LSL/TCP communication, mock amplifier testing, and modular Python project organization.

## 2. Core Rules

When using this skill, the assistant must confirm critical parameters through dialogue before formal design or code generation. These parameters include the stimulus interface, experiment timing, display hardware, acquisition device, amplifier, trigger, decoder algorithm, and online communication.

If the user request is not covered by the reference project, the assistant should inspect the official MetaBCI modules and examples first. If MetaBCI also lacks a relevant reference, the assistant must tell the user clearly and ask whether to design from scratch or adjust the requirement.

All newly generated README files, Python comments, and docstrings must be written in Chinese. Python docstrings should follow Google style.

## 3. Directory Structure

```text
visual-bci-experiment-skill/
  SKILL.md
  README.md
  README.zh-CN.md
  LICENSE
  agents/
    openai.yaml
  assets/
    visual_bci_params/
      README.md
      intake_template.md
      stim_config_template.py
      layout_config_template.py
      offline_decoder_config_template.py
      online_decoder_config_template.py
  references/
    intake-template.md
    project-pattern.md
  scripts/
    scaffold_visual_bci_project.py
```

## 4. Install Locally for Codex

Copy or clone this repository into the Codex skills directory:

```powershell
git clone https://github.com/<your-name>/visual-bci-experiment-skill.git C:\Users\<you>\.codex\skills\visual-bci-experiment-skill
```

If you already have a local working copy, you can copy it directly to:

```text
C:\Users\<you>\.codex\skills\visual-bci-experiment-skill
```

## 5. Usage

Invoke the skill explicitly in Codex:

```text
Use $visual-bci-experiment-skill to help me design a MetaBCI-based online/offline SSVEP experiment project.
```

The first step should be asking for and confirming parameters, not generating the program directly. The user can answer in chat or fill in `assets/visual_bci_params/intake_template.md` first.

## 6. Parameters the User Should Provide

Before formal code generation, prepare the following information:

- Paradigm type: SSVEP, P300, hybrid, offline, online, or offline + online.
- Stimulus interface: checkerboard, grid, keyboard, ring, or custom layout.
- Stimulus count: target count, command labels, positions, and sizes.
- Experiment timing: cue, rest, stimulus, feedback, repetitions, and block count.
- Display information: resolution, physical width, viewing distance, screen id, and refresh rate.
- Acquisition information: amplifier model, sampling rate, channel count, channel order, and marker rule.
- Trigger information: trigger device, port, label rule, and communication protocol.
- Decoder algorithm: FBTRCA, FBTDCA, FBCCA, CCA, TRCA, TDCA, or a custom algorithm.
- Online communication: TCP address, packet format, LSL source id, timeout, and mock decode policy.

## 7. Acknowledgements

- [MetaBCI](https://github.com/TBC-TJU/MetaBCI)
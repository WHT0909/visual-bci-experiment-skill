# visual-bci-experiment-skill

中文 | [English](README.md)

## 1. 项目简介

`visual-bci-experiment-skill` 是一个 Codex skill，用于辅助生成和改造基于 MetaBCI 的视觉型脑机接口实验项目。它重点面向 SSVEP 刺激范式、离线解码训练、在线解码闭环、LSL/TCP 通信、mock 放大器联调，以及模块化 Python 项目组织。

## 2. 核心规则

使用本 skill 时，必须先通过对话确认关键参数，然后才能开始正式设计或写代码。关键参数包括刺激界面、实验时序、显示器、采集设备、放大器、trigger、解码算法和在线通信。

如果用户需求在参考项目中找不到对应实现，应优先查看 MetaBCI 的官方模块和示例。如果 MetaBCI 中也没有可参考实现，必须明确告知用户，再询问是否从头设计或调整需求。

所有新生成的 README、Python 注释和 docstring 必须使用中文。Python docstring 应采用 Google 风格。

## 3. 目录结构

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

## 4. 安装到本地 Codex

将本仓库复制或克隆到 Codex 的 skills 目录下：

```powershell
git clone https://github.com/<your-name>/visual-bci-experiment-skill.git C:\Users\<you>\.codex\skills\visual-bci-experiment-skill
```

如果已经有本地工作副本，也可以直接复制到：

```text
C:\Users\<you>\.codex\skills\visual-bci-experiment-skill
```

## 5. 使用方式

在 Codex 中显式调用：

```text
使用 $visual-bci-experiment-skill 帮我设计一个基于 MetaBCI 的 SSVEP 在线/离线实验项目。
```

skill 的第一步应该是询问并确认参数，而不是直接生成程序。用户可以在对话中回答，也可以先填写 `assets/visual_bci_params/intake_template.md`。

## 6. 用户需要提供的参数

正式生成程序前，建议准备以下信息：

- 范式类型：SSVEP、P300、混合范式，离线、在线或离线 + 在线。
- 刺激界面：棋盘、网格、键盘、环形或自定义布局。
- 刺激数量：目标数量、指令标签、位置和大小。
- 实验时序：cue、休息、刺激、反馈、重复次数和 block 数量。
- 显示器信息：分辨率、物理宽度、观看距离、屏幕编号和刷新率。
- 采集信息：放大器型号、采样率、通道数、通道顺序和 marker 规则。
- trigger 信息：trigger 设备、端口、标签规则和通信协议。
- 解码算法：FBTRCA、FBTDCA、FBCCA、CCA、TRCA、TDCA 或自定义算法。
- 在线通信：TCP 地址、数据包格式、LSL source id、超时和 mock decode 策略。

## 7. 致谢

- [MetaBCI](https://github.com/TBC-TJU/MetaBCI)
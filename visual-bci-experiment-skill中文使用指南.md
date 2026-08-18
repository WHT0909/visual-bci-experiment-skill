# visual-bci-experiment-skill 中文使用指南

`visual-bci-experiment-skill` 用于辅助设计基于 MetaBCI 的视觉型脑机接口实验程序，重点覆盖 SSVEP 刺激范式、离线解码训练、在线解码闭环、LSL/TCP 通信、mock 放大器联调，以及类似示例工程的模块化 Python 项目组织。

## 适用场景

当你需要让 Codex 生成或改造视觉 BCI 范式程序时，可以显式调用：

```text
使用 $visual-bci-experiment-skill 帮我设计一个基于 MetaBCI 的 SSVEP 在线/离线实验项目。
```

这个 skill 会要求程序遵循类似示例工程的组织方式：一个主刺激入口 `stim_showcase.py` 创建 MetaBCI `Experiment`，并通过 `experiment.register_paradigm(...)` 挂载多个刺激范式；离线解码使用 `python -m offline_decoder`；在线解码使用 `python -m online_decoder`；公共逻辑放入 `configs/`、`utils/`、`scripts/` 等模块。

重要：触发 skill 后，第一步必须是和用户对话确认参数，而不是直接写设计或代码。即使用户提供了配置文件，Codex 也必须先把关键参数复述出来，请用户确认或修正。

## 使用前需要提供什么

正式生成程序前，请先通过对话或配置文件提供以下信息。可以一次性给出，也可以先给已知部分，未知项标注为“待定”。如果无法提供部分非关键参数，可以使用默认值；但放大器协议、通道顺序、trigger 规则等硬件相关信息必须确认。

### 1. 范式类型

- 使用 SSVEP、P300、混合范式，还是其他视觉 BCI 范式。
- 需要离线采集、在线闭环，还是离线 + 在线都需要。
- 是每个刺激块独立编码，还是多个指令复用少量频率/相位编码。
- 是否需要自动分区、候选集筛选或其他用户指定的候选集机制。
- 主刺激界面需要挂载哪些模式，例如：
  - `Pure SSVEP Offline`
  - `Pure SSVEP Online`
  - `SSVEP + Auto Region Offline`
  - `SSVEP + Auto Region Online`
  - `Demo Autoplay`

### 2. 视觉布局

- 布局形式：棋盘、网格、键盘、环形、左右分区、自定义界面等。
- 刺激方块数量和每个方块的指令文字。
- 每个刺激方块的位置、大小、颜色、字体，或布局生成规则。
- 是否需要中央反馈区、输入预览区、目标提示符、演示文本等。
- 设计坐标分辨率，例如 `1920 x 1080`。

### 3. 实验时序

- 进入范式后的静态显示时间。
- cue/index 目标提示时间。
- 休息时间。
- SSVEP 闪烁/刺激时间。
- 反馈显示时间。
- 每个 block 的重复次数。
- block 数量。
- trial 顺序：随机、顺序、指定序列。
- demo/autoplay 的演示输入序列。

### 4. 显示器和刺激硬件

- 显示器分辨率。
- 显示器物理宽度，单位 cm。
- 被试到屏幕距离，单位 cm。
- 屏幕编号 `SCREEN_ID`。
- 是否全屏。
- 刷新率，例如 60 Hz、120 Hz、144 Hz。
- PsychoPy/MetaBCI 运行环境信息。

### 5. Trigger、采集和放大器

- trigger 端口，例如 `COM33`，无 trigger 时可设为 `None`。
- trigger 设备类型，例如 `NeuroScan`、`Neuracle`，或其他设备。
- 放大器型号。
- 原始采样率。
- EEG 通道数。
- 通道名称和顺序。
- marker/trigger 通道约定。
- 在线数据来源：TCP、SDK、文件回放，或其他方式。
- 如果使用 TCP，需要提供地址、端口和数据包格式。

### 6. 解码算法和训练参数

- 使用的解码算法，例如 `FBTRCA`、`FBTDCA`、`FBCCA`、CCA、TRCA、TDCA，或自定义算法。
- 离线训练数据路径和 run 编号。
- 训练使用的 EEG 通道。
- epoch 截取时间窗，例如 `[0.14, 2.14]`。
- 原始采样率和目标采样率。
- 工频陷波参数。
- filterbank 频带设置。
- CCA/TDCA 所需谐波数、padding、成分数等。
- 模型保存文件名规则。

### 7. 在线闭环通信

- 在线反馈 LSL source id。
- 候选集 LSL source id。
- 候选集包格式和最大候选数量。
- 在线反馈等待超时时间。
- 候选集等待超时时间。
- 是否启用 mock decode。
- 是否需要 mock EEG TCP server。
- 键盘输入由刺激端执行，还是由解码端执行。通常建议只保留一个执行方，避免重复输入。

## 参数模板

当前仓库提供了一套可直接填写的模板，位于：

```text
assets/visual_bci_params/
```

包含：

- `intake_template.md`：用于第一轮对话确认的参数清单。
- `stim_config_template.py`：刺激端、显示器、时序、编码、LSL、trigger 参数。
- `layout_config_template.py`：指令文字、位置、编码索引、区域定义。
- `offline_decoder_config_template.py`：离线 BDF、通道、epoch、算法、滤波器组、模型保存参数。
- `online_decoder_config_template.py`：在线模型、TCP 数据源、LSL、mock decode、worker 参数。

推荐流程是先填写 `intake_template.md`，或直接在对话中回答同样的问题。Codex 必须先复述并确认参数，确认后才能创建项目、写刺激界面和写解码器。

## 生成物写作规范

- 所有新生成的 `README` 文件必须使用中文。
- 所有新生成的 Python 注释和 docstring 必须使用中文。
- Python docstring 需要采用 Google 风格，函数和类都要写清楚 `Args`、`Returns` 等字段。
- 如果模板或脚手架里已有英文说明，也要在正式生成代码时改成中文。

## 推荐提供方式

### 方式 A：对话提供

你可以直接描述需求，例如：

```text
使用 $visual-bci-experiment-skill 设计一个 40 指令 SSVEP 网格范式。
需要离线采集和在线闭环。显示器 2560x1440，刷新率 120 Hz。
刺激时间 0.5 s，cue 0.5 s，休息 0.2 s，每个 block 重复 5 次。
解码算法使用 FBTRCA 和 FBTDCA。放大器 64 通道，采样率 1000 Hz。
```

Codex 会继续追问缺失的信息。

### 方式 B：提供配置文件

也可以提供一个 `configs/` 文件夹或一个参数文件。推荐结构如下：

```text
configs/
  stim_config.py
  layout_config.py
  offline_decoder_config.py
  online_decoder_config.py
```

如果你已有旧项目，可以让 Codex 先读取旧项目的 `configs/`，再按新需求迁移。

## 默认参数策略

用户无法提供部分参数时，Codex 可以先采用模板中的默认值，特别是：

- 常见解码算法：`FBTRCA`、`FBTDCA`、`FBCCA`。
- 默认 SSVEP 频率和相位间隔。
- 默认滤波器组。
- 默认 epoch 窗口 `[0.14, 2.14]`。
- 默认目标采样率 `250 Hz`。
- 默认 LSL source id。

以下信息不能随意猜测，必须向用户确认：

- 放大器型号和在线数据包格式。
- EEG 通道顺序和 marker 通道位置。
- trigger 设备类型和端口。
- 显示器真实刷新率。
- 用户指定但示例工程和 MetaBCI 都没有覆盖的新范式或新算法。

## 参考优先级

当你的需求在示例工程中能找到对应写法时，优先复用示例工程的组织方式和代码风格。

当需求在示例工程中找不到相应参考时，必须优先查看 MetaBCI 的官方模块和 demos，例如 `metabci.brainstim`、`metabci.brainflow`、`metabci.brainda`。

如果 MetaBCI 中也没有对应范式、算法、放大器协议或硬件集成参考，Codex 必须明确告诉你“当前示例工程和 MetaBCI 中都没有可直接参考的实现”，然后再询问是否从头设计或调整需求。

## 生成项目后的推荐目录

skill 倾向生成如下结构：

```text
stim_showcase.py
configs/
offline_decoder/
online_decoder/
utils/
scripts/
data/
models/
run_log/
MetaBCI/
```

如果新项目根目录下没有 `MetaBCI/`，需要从官方仓库拉取：

```powershell
git clone https://github.com/TBC-TJU/MetaBCI.git MetaBCI
```

## 最小启动流程

1. 先运行刺激端 demo，确认布局和闪烁正常：

```powershell
python .\stim_showcase.py
```

2. 采集离线 BDF 数据后，训练模型：

```powershell
python -m offline_decoder
```

3. 无真实设备时，先启动 mock EEG TCP server，再启动在线解码：

```powershell
python .\scripts\mock_eeg_tcp_server.py
python -m online_decoder
```

4. 最后启动刺激端并选择在线范式：

```powershell
python .\stim_showcase.py
```

## 注意事项

- SSVEP 对刷新率敏感，显示器真实刷新率必须和配置一致。
- 离线和在线的采样率、通道顺序、epoch 时间窗必须一致。
- trigger 标签必须先检查，BDF 中没有正确 marker 时不要急着训练模型。
- mock decode 只能验证通信流程，不能代表真实解码准确率。
- 真实键盘输入只能由一个进程负责，通常建议由刺激端统一执行。

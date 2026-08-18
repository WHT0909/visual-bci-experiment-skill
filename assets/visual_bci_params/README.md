# 视觉 BCI 参数模板

这个目录是给 `visual-bci-experiment-skill` 用的参数收集入口。推荐做法是先让用户填写 `intake_template.md`，再根据答案复制下面的 Python 模板到新项目的 `configs/` 目录。

## 文件顺序

1. `intake_template.md`：先确认需求，尤其是刺激界面、实验模式、显示器、放大器、trigger、通道顺序和在线通信。
2. `stim_config_template.py`：刺激端与显示器参数。
3. `layout_config_template.py`：布局与指令位置。
4. `offline_decoder_config_template.py`：离线解码参数。
5. `online_decoder_config_template.py`：在线解码参数。

## 使用原则

- 可以默认的参数：常见 SSVEP 解码算法、filterbank、谐波数、目标采样率、模型文件命名。
- 必须确认的参数：刺激布局、目标数量、时序、显示器刷新率、放大器型号、trigger 规则、通道顺序、TCP/SDK 协议。
- 如果用户给了半成品配置，也要先复述并确认关键参数，再开始写程序。

## 迁移方式

1. 把对应模板复制到新项目的 `configs/`。
2. 去掉 `_template` 后缀。
3. 把 TODO 改成真实参数。
4. 如果某项确实暂时不知道，就保留默认值并标记 TODO，但只有在用户确认可以这样做之后才使用。

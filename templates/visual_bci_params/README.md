# 视觉 BCI 范式参数模板

这个目录提供给用户在正式生成程序前填写参数。模板采用 Python 配置文件形式，结构参考示例工程的 `configs/` 目录，并保留通用视觉 BCI 范式所需的核心参数。

推荐填写顺序：

1. `stim_config_template.py`：显示器、时序、刺激编码、通信 ID、键盘输出等刺激端参数。
2. `layout_config_template.py`：指令文字、刺激块位置、复用编码索引。
3. `offline_decoder_config_template.py`：BDF 数据、通道、epoch、算法、滤波器组和模型保存参数。
4. `online_decoder_config_template.py`：在线模型、TCP 数据源、LSL、mock decode 和 worker 参数。

用户无法确定的非关键参数可以保留默认值。硬件协议、通道顺序、trigger 规则和在线 TCP 数据包格式不要随意猜测，应标为 TODO 并在生成程序前确认。

如果需求无法从示例工程中找到相应参考，应优先查看 MetaBCI 官方实现；如果 MetaBCI 中也没有参考，需要明确告知用户。

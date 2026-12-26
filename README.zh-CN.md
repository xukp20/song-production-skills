# 歌曲制作 Skills

面向已经提供的音源、伴奏、歌词和词本的可组合 Agent Skills。各模块可以单独安装和使用，不绑定特定系统、AI 服务、目录结构、画面主题或硬件。**不包含资源获取流程**。

## 模块

| 模块 | 任务 |
|---|---|
| audio-prepare | 音频检查、版本匹配、已有伴奏对齐 |
| vocal-separation | 根据环境选择人声/伴奏分离模型并比较质量 |
| vocal-role-analysis | 角色辨识、独唱、群唱、交叉和真实重叠 |
| audio-mixing | 纯伴奏、保留伴唱、按角色练习版及自然延音 |
| lyrics-reconcile | 根据已有词本、音源和本地 ASR 校对版本 |
| lyrics-translation | 保持语义和片段对应的多语言翻译 |
| lyrics-alignment | 实际开口与结束、长音、重叠和字幕时序 |
| subtitle-layout | 单栏轮唱、连续重叠双栏、语言换行 |
| subtitle-visual-design | 不同比例和主题、字幕安全区、背景设计 |
| subtitle-render | SRT/VTT/ASS、可编辑 PPTX、MP4 |
| production-review | 分层质量检查与局部回归 |
| song-production | 可选顶层流程，按已有资源和目标选择步骤 |

详见 [英文目录](README.md) 和各 `skills/<name>/SKILL.md`，不要求一次加载全部。已有批准的伴奏或字幕可以直接复用；仅修改背景时无需重跑歌词、ASR 或分离。多人歌曲的说话人分段只能作为辅助证据，不能直接当作准确的歌手辨识。主唱和伴唱有重叠时保留实际伴唱尾音，基于可用模型和听感判断，不强行保证完美分离。

## 使用

```sh
python scripts/install.py --dest ~/.codex/skills --skill subtitle-layout --dry-run
python scripts/install.py --dest ~/.codex/skills --skill subtitle-layout
```
可以使用多个 `--skill` 或 `--all`；Windows 或其他 Agent 请明确指定对应目录。不自动修改 Agent 配置、安装模型或覆盖已有 Skills。

```sh
python scripts/doctor.py
python skills/subtitle-render/scripts/render.py examples/cues.json example.ass
python -m unittest discover -s tests -v
```

可编辑 PPTX 需 python-pptx，MP4 需带 libass 和 libx264 的 FFmpeg。提供经典 4:3 / 16:9 参数模板；也可选择自己喜欢的背景与工具。普通轮唱采用单栏，连续重叠不同歌词才使用双栏，且应避免句内布局闪动。字幕的显示时间和演唱的实际声学时间分开维护。可用音频分离后端及 ASR 路线详见相应 Skills 的参考文档；不把未测试的模型当成既定最优方案。

本仓库仅包含通用流程、脚本、原创测试文本，不分发歌曲音源、乐谱、真实歌词或模型权重。使用者需提供合法可用的素材；外部工具和模型各有自己的许可。

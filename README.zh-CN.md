<div align="center">

# Song Production Skills · 歌曲制作 Skills

**可组合的歌曲音频处理、歌词时间轴、多语言舞台字幕与叙事 MV Agent Skills。**

[![Checks](https://github.com/xukp20/song-production-skills/actions/workflows/check.yml/badge.svg)](https://github.com/xukp20/song-production-skills/actions/workflows/check.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
![Skills](https://img.shields.io/badge/Agent_Skills-14-5865F2)

[English](README.md) · [安装](#安装) · [模块](#模块) · [快速开始](#快速开始) · [能力边界](#能力边界)

</div>

制作纯伴奏、保留伴唱的练习版，校验歌曲歌词与实际演唱版本，制作双语/三语舞台彩幕，或制作参考资料驱动的静态叙事 MV。**从已有素材出发，按需求使用独立模块**，而不是固定的单体工作流。模型、硬件、软件、背景、画面比例和 Agent 均可替换。

## 特点

- 音频处理和歌词字幕完全分离，可以独立运行。
- 关注歌曲特有的问题：真实重叠对唱、独唱与群唱切换、长音、伴唱尾音、角色归属、译文分句。
- 叙事 MV 与演出字幕版分开设计，锁定人物、空间和画面时间轴；动态镜头按需选用。
- 提供可复用的轻量脚本与多种后端参考，不强制安装额外模型。
- 原始素材保持不变，检查发现的问题可局部修复，不必重新生成所有成品。

## 安装

```bash
npx skills add xukp20/song-production-skills
npx skills add xukp20/song-production-skills --skill lyrics-alignment
```

或使用离线安装器（Python 3.10+）：

```bash
git clone https://github.com/xukp20/song-production-skills.git
cd song-production-skills
python scripts/install.py --dest ~/.codex/skills --skill subtitle-render --dry-run
python scripts/install.py --dest ~/.codex/skills --skill subtitle-render
python scripts/doctor.py
```

支持重复指定 `--skill` 或使用 `--all`。Windows 和其他 Agent 请指定实际的 Skills 目录。安装器只复制指定技能的完整目录，不覆盖、不修改 Agent 配置、不自动下载模型权重。

## 模块

| 层次 | Skill | 职责 |
|---|---|---|
| 音频 | [audio-prepare](skills/audio-prepare/) | 音频格式与版本检查、已有伴奏对齐 |
| | [vocal-separation](skills/vocal-separation/) | 选择人声/伴奏/伴唱分离模型、比较质量 |
| | [vocal-role-analysis](skills/vocal-role-analysis/) | 独唱、群唱、轮唱和重叠角色的证据分析 |
| | [audio-mixing](skills/audio-mixing/) | 对齐音轨混合、主唱消除、伴唱和尾音保留 |
| 歌词 | [lyrics-reconcile](skills/lyrics-reconcile/) | 已有词本与录音版本比对、辅助 ASR |
| | [lyrics-translation](skills/lyrics-translation/) | 保留语义及段落对应的多语言翻译 |
| | [lyrics-alignment](skills/lyrics-alignment/) | 实际开口、结束和字幕显示时间轴 |
| 画面 | [subtitle-layout](skills/subtitle-layout/) | 单栏轮唱、连续重叠双栏、自然换行 |
| | [subtitle-visual-design](skills/subtitle-visual-design/) | 比例、视觉主题与字幕安全区 |
| | [visual-asset-generation](skills/visual-asset-generation/) | 史料、角色和空间母图、画风与连续性 |
| | [narrative-mv](skills/narrative-mv/) | 统一帧时钟，人物调度、机位、光照与静态/动态分镜检验 |
| | [subtitle-render](skills/subtitle-render/) | SRT/VTT/ASS、可编辑 PPTX、MP4 |
| 验收 | [production-review](skills/production-review/) | 分层检查，只复查变化影响的内容 |
| 编排 | [song-production](skills/song-production/) | 可选顶层流程，按已有素材跳过不必要步骤 |

## 快速开始

可以通过如下组合选择入口：

- 只提供原唱，需要伴奏：音频检查 → 分离 → 验收。
- 已有干净且匹配的伴奏：无需分离，直接进行歌词校对、时间轴与字幕。
- 已有分离音轨，需要保留伴唱：按实际声学区间混音，确保尾音和重叠伴唱不中断。
- 已有认可的歌词时间轴：直接调整主题、比例、渲染。
- 多人歌曲：角色分析和证据核验是可选增强，不假设普通语音识别足以准确区分合唱。
- 已有音频、字幕时间轴和配图，需要叙事 MV：视觉素材 → 叙事 MV → 验收。优先使用静态图，动态为可选优化，演出字幕版使用独立背景布局。

**验证原创分镜测试数据：**

```bash
python skills/narrative-mv/scripts/validate_plan.py skills/narrative-mv/assets/example-shot-plan.json
```

该工具只检查帧区间覆盖、重复素材原因和动态播放约束，不负责渲染或判断美术及音乐质量。

**用仓库的原创测试文本做无声字幕预览：**

```bash
python skills/subtitle-render/scripts/render.py examples/cues.json out/sample.ass
python skills/subtitle-render/scripts/render.py examples/cues.json out/sample.mp4
python -m pip install python-pptx
python skills/subtitle-render/scripts/render.py examples/cues.json out/sample.pptx --profile skills/subtitle-render/assets/classic-16x9.json
```

<table>
<tr><td align="center"><strong>4:3 · 舞台</strong></td><td align="center"><strong>16:9 · 宽屏</strong></td></tr>
<tr>
<td><img src="docs/images/duet-4x3.png" alt="4:3 双语双栏字幕示例" width="400"></td>
<td><img src="docs/images/duet-16x9.png" alt="16:9 双语双栏字幕示例" width="400"></td>
</tr>
</table>

这是参考渲染器的实际输出，用于展示简单的双语双栏样式。纯黑仅是基础模板，可以传入背景图或换用自定义渲染器。SRT/VTT 会将双栏平铺为文本，PPTX 可编辑但不会自动翻页，ASS/MP4 示例不包含音节高亮。

## 架构与后端

音频与歌词字幕为相互独立的处理分支，不过必要时共享时间轴与角色证据。通过 [字幕数据格式](schemas/cues.schema.json)、[数据边界](docs/contracts.md)、可替换视觉参数和音轨侧车信息实现衔接，无全局强制配置。见[英文 README 中的架构图](README.md#architecture)。

- 分离：UVR、audio-separator、Demucs 等；参考[后端指南](skills/vocal-separation/references/backends.md)。
- ASR 和对齐：faster-whisper、WhisperX、适合语言的歌唱对齐模型；参考[识别指南](skills/lyrics-reconcile/references/recognition.md)。
- 音频与视频：FFmpeg；PPTX 可选 python-pptx。
- CPU、CUDA、macOS 加速支持取决于实际模型与运行时。不能用未实测路线做效果保证。

```bash
python scripts/doctor.py
python -m unittest discover -s tests -v
```

CI 在 Linux、macOS、Windows 检查基础功能，在 Linux 核实 FFmpeg 能力并运行视频集成测试；其他平台具备 FFmpeg 时也会运行。测试覆盖独立安装、中文/空格路径、无效字幕时间、单双栏布局、可编辑幻灯片、削波拒绝、分镜帧区间及动态模式约束。自动化测试不等同于声部分离、角色身份和歌词正确性的人工验收。

## 能力边界

仅提供通用流程、脚本和原创测试素材。不包含音源、现有歌曲歌词、受保护乐谱的获取或分发、发布平台配置、账号信息与模型权重。用户自行提供合法可用素材。仓库采用 [MIT 许可](LICENSE)，外部工具和模型遵循自身许可条件。

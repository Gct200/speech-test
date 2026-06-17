# Qwen3-TTS 项目文件说明手册

> 本文档面向本项目的实际使用者，逐一说明各脚本和目录的用途、使用方法与注意事项。

---

## 目录

- [项目概览](#项目概览)
- [环境要求与安装](#环境要求与安装)
- [根目录脚本](#根目录脚本)
  - [download_model.py](#download_modelpy)
  - [md.py](#mdpy)
  - [transapi.py](#transapipy)
  - [clone_and_synthesize.py](#clone_and_synthesizepy)
- [examples/ — 官方示例脚本](#examples--官方示例脚本)
  - [test_model_12hz_custom_voice.py](#test_model_12hz_custom_voicepy)
  - [test_model_12hz_voice_design.py](#test_model_12hz_voice_designpy)
  - [test_model_12hz_base.py](#test_model_12hz_basepy)
  - [test_tokenizer_12hz.py](#test_tokenizer_12hzpy)
- [finetuning/ — 微调流程](#finetuning--微调流程)
- [models/ — 本地模型文件](#models--本地模型文件)
- [qwen_tts/ — 核心 Python 包](#qwen_tts--核心-python-包)
- [assets/ — 资源文件](#assets--资源文件)
- [典型使用流程图](#典型使用流程图)

---

## 项目概览

本项目是 **Qwen3-TTS** 的本地部署与二次开发工作区，集成了以下能力：

| 能力 | 对应模型 | 对应脚本 |
|---|---|---|
| 自定义音色 TTS（9 种内置音色） | Qwen3-TTS-12Hz-1.7B/0.6B-CustomVoice | `examples/test_model_12hz_custom_voice.py` |
| 声音设计（自然语言描述音色） | Qwen3-TTS-12Hz-1.7B-VoiceDesign | `examples/test_model_12hz_voice_design.py` |
| 声音克隆（3 秒参考音频） | Qwen3-TTS-12Hz-1.7B/0.6B-Base | `clone_and_synthesize.py`, `examples/test_model_12hz_base.py` |
| 音频 Tokenizer 编解码 | Qwen3-TTS-Tokenizer-12Hz | `examples/test_tokenizer_12hz.py` |
| 音频转录（Whisper） | — | `md.py` |
| 音频转录 + 翻译 → MD | — | `transapi.py` |

---

## 环境要求与安装

```bash
# 推荐创建独立 conda 环境
conda create -n qwen3-tts python=3.12 -y
conda activate qwen3-tts

# 安装依赖
pip install -U qwen-tts

# 可选：安装 FlashAttention 2（减少显存占用，需要兼容 GPU）
pip install -U flash-attn --no-build-isolation
# 如果内存 < 96GB，限制并行编译
MAX_JOBS=4 pip install -U flash-attn --no-build-isolation
```

**主要依赖版本（来自 pyproject.toml）：**

| 包 | 版本 |
|---|---|
| transformers | 4.57.3 |
| accelerate | 1.12.0 |
| librosa | latest |
| torchaudio | latest |
| soundfile | latest |
| onnxruntime | latest |

> ⚠️ **注意**：transformers 版本固定为 `4.57.3`，请勿随意升级，否则可能导致模型加载失败。

---

## 根目录脚本

### `download_model.py`

**用途：** 从 ModelScope 下载指定模型到本地 `./models` 目录。

**使用方法：**

```bash
python download_model.py
```

**当前配置：** 下载 `Qwen/Qwen3-TTS-12Hz-1.7B-CustomVoice`，存入 `./models`。

**注意事项：**
- 如需下载其他模型，直接修改脚本中的 `snapshot_download(...)` 参数。
- 国内网络推荐使用 ModelScope（已预配置），国际环境可改用 HuggingFace CLI。
- 模型文件较大（数 GB），请确保磁盘空间充足。
- 下载完成后脚本会打印实际存储路径，用于后续脚本的 `model_name` 配置。

---

### `md.py`

**用途：** 使用 Whisper 对音频文件进行语音识别（ASR），将结果保存为带时间戳的 Markdown 表格文件。这是 **transapi.py** 的上游步骤，也可单独使用。

**使用方法：**

1. 修改脚本顶部的配置变量：

```python
audio_file = "text.m4a"   # 输入音频文件路径
output_md  = "text.md"    # 输出 MD 文件路径
model      = "small"      # Whisper 模型大小：tiny / base / small / medium / large
language   = "en"         # 音频语言代码
```

2. 运行脚本：

```bash
python md.py
```

**输出格式：** 生成含分段时间戳的 Markdown 表格，示例：

```
| # | 开始时间 | 结束时间 | 时长 | 文本内容 |
|---|----------|----------|------|----------|
| 1 | 00:00:01,000 | 00:00:04,500 | 3.5s | Hello world |
```

**注意事项：**
- 需要额外安装 `whisper`：`pip install openai-whisper`
- Whisper 模型越大，识别精度越高，但速度越慢、显存占用越大。推荐英语内容使用 `small` 或 `medium`。
- 输出的 MD 文件可直接作为 `transapi.py` 的输入（文本模式）。
- 输入格式支持常见音频格式（wav、mp4、m4a 等），但需要系统安装 `ffmpeg`。

---

### `transapi.py`

**用途：** 综合管线脚本：接受**音频文件**或**已有 MD 文本文件**作为输入，调用 Whisper 转录（可选）+ 大模型 API 翻译，最终生成**中英对照 Markdown 文件**，供后续配音脚本使用。

**使用方法：**

1. 配置脚本顶部的变量：

```python
output_md   = "斯坦福llm01_中英对照.md"  # 输出文件名
model_name  = "small"                     # Whisper 模型
language    = "en"                        # 原始语言
LLM_API_KEY = "YOUR_API_KEY"             # 大模型 API Key
LLM_API_URL = "https://..."              # API 地址（如通义千问）
LLM_MODEL   = "model_name"              # 模型名称
CHUNK_SIZE  = 3                          # 每批翻译的段数
```

2. 运行并按提示选择输入模式：

```bash
python transapi.py
# 提示选择：
# 1. 音频文件（会先用 Whisper 转录）
# 2. 文本文件（读取已有 MD 表格中的分段数据）
```

**输出格式：** 生成包含以下结构的 MD 文件：
- 中英对照表格（带时间戳）
- `## 🎬 中文配音文本` 章节（纯中文，供 `clone_and_synthesize.py` 读取）
- `## 📖 英文原文` 章节

**注意事项：**
- API Key 请勿硬编码后提交到公开仓库，建议使用环境变量替代。
- `CHUNK_SIZE` 过大可能导致翻译丢失行；推荐保持 3～5。
- 翻译结果依赖 API，网络异常时单批次会标记为 `[翻译失败]`，不会中断整体流程。
- 输入文本文件模式下，要求 MD 文件中存在带 `|` 分隔的表格（`md.py` 输出格式）。
- 若翻译 API 返回了合并行，时间戳匹配将失败，出现 `[翻译缺失]`，此时可尝试减小 `CHUNK_SIZE`。

---

### `clone_and_synthesize.py`

**用途：** 本项目的**核心配音主脚本**。读取 `transapi.py` 生成的中英对照 MD 文件，提取中文配音文本与时间轴信息，使用 Qwen3-TTS-Base 模型（声音克隆模式）批量生成每段音频，最终按时间轴合并为完整音频文件 `final_course.wav`。

**使用流程：**

1. 配置脚本顶部变量：

```python
reference_audio = 'my_voice.wav'     # 参考音频（用于克隆的声音样本，建议 3~10 秒）
reference_text  = "..."              # 参考音频的文字内容（越准确越好）
output_dir      = 'course_audio'    # 输出目录
model_name      = r'C:\Qwen3-TTS\models\Qwen\Qwen3-TTS-12Hz-1.7B-Base'  # 本地模型路径
```

2. 运行脚本，输入 MD 文件路径：

```bash
python clone_and_synthesize.py
# 提示：输入文本：<你的中英对照 MD 文件路径>
# 按 Enter 开始批量配音
```

**输出：**
- `course_audio/segment_001.wav` ... 每段音频
- `course_audio/配音报告.md` — 含片段清单与时长统计
- `course_audio/final_course.wav` — 按时间轴合并后的完整音频

**注意事项：**
- **参考音频质量极为关键**：建议使用干净无噪、3～10 秒的单人录音，且参考文本与音频内容严格对应。
- 脚本顶部硬编码了 `ffmpeg` 路径 `D:\ffmpeg\bin`，如路径不同请修改 `os.environ["PATH"]` 那一行。
- 模型路径 `model_name` 默认指向 `C:\Qwen3-TTS\models\...`，请根据实际下载位置修改。
- 合并时使用 **librosa** 做时长拉伸（限制在 0.8×～1.25× 范围内），超出该范围的片段会直接截断，可能导致语速不自然。
- 每处理 50 段会触发一次 `gc.collect()` + `torch.cuda.empty_cache()` 以防 OOM。
- 参考音频峰值超过 0.95 时会自动归一化（原地写入），请注意备份原始文件。

**完整工作流（端到端）：**

```
原始音频/视频
    │
    ▼
md.py（Whisper 转录 → text.md）
    │
    ▼
transapi.py（翻译 → 中英对照 MD）
    │
    ▼
clone_and_synthesize.py（TTS 配音 → final_course.wav）
```

---

## examples/ — 官方示例脚本

这些脚本是官方提供的功能验证示例，展示 qwen_tts 包的 API 用法，可直接运行测试。

### `test_model_12hz_custom_voice.py`

**用途：** 演示使用内置音色（Custom Voice）进行单条和批量 TTS 合成。

**运行：**

```bash
python examples/test_model_12hz_custom_voice.py
```

**输出：** `qwen3_tts_test_custom_single.wav`、`qwen3_tts_test_custom_batch_0.wav` 等。

**支持的内置音色：**

| 音色名 | 描述 | 母语 |
|---|---|---|
| Vivian | 明亮微锋少女声 | 中文 |
| Serena | 温柔甜美少女声 | 中文 |
| Uncle_Fu | 低沉醇厚中年男声 | 中文 |
| Dylan | 清晰自然北京男声 | 中文（北京话） |
| Eric | 略带沙哑成都男声 | 中文（四川话） |
| Ryan | 节奏感强劲男声 | 英文 |
| Aiden | 阳光美式男声 | 英文 |
| Ono_Anna | 轻盈活泼日语女声 | 日语 |
| Sohee | 温暖富情感韩语女声 | 韩语 |

**注意事项：**
- 使用母语语种时音质最佳，其他语种也支持但效果可能略降。
- `instruct` 参数可传入自然语言情绪/风格指令（如"用特别愤怒的语气说"），不需要时传空字符串 `""`。
- 需要 GPU（`cuda:0`），建议显存 ≥ 8GB。

---

### `test_model_12hz_voice_design.py`

**用途：** 演示使用自然语言描述设计一个全新音色并合成语音（Voice Design）。

**运行：**

```bash
python examples/test_model_12hz_voice_design.py
```

**输出：** `qwen3_tts_test_voice_design_single.wav`、`qwen3_tts_test_voice_design_batch_0.wav` 等。

**注意事项：**
- `instruct` 为**必填项**，描述越具体（年龄、性别、音色特点、情绪、语速等），结果越准确。
- 每次生成结果存在随机性，如不满意可多次运行取最佳。
- 与 `clone_and_synthesize.py` 结合使用时，可先用本脚本生成参考音频，再用 Base 模型克隆该音色，实现一致性复用。

---

### `test_model_12hz_base.py`

**用途：** 全面演示 Base 模型（声音克隆）的各种使用模式，包括：
- 单条/批量直接克隆
- 预构建 `voice_clone_prompt` 缓存以复用（避免重复提取特征）
- ICL 模式 vs. x-vector-only 模式对比

**运行：**

```bash
python examples/test_model_12hz_base.py
```

**输出：** `qwen3_tts_test_voice_clone_output_wav/` 目录下多个 wav 文件。

**注意事项：**
- `x_vector_only_mode=True` 时不需要 `ref_text`，但克隆相似度通常低于 ICL 模式（默认 False）。
- 多次生成同一说话人时，推荐使用 `create_voice_clone_prompt` 缓存提示特征，避免重复计算，提升速度。
- 参考音频支持本地路径、URL、base64 字符串、`(numpy_array, sample_rate)` 元组四种格式。

---

### `test_tokenizer_12hz.py`

**用途：** 演示 `Qwen3TTSTokenizer` 的音频编码（encode）与解码（decode）能力，适用于音频传输、特征提取或训练数据准备场景。

**运行：**

```bash
python examples/test_tokenizer_12hz.py
```

**注意事项：**
- Tokenizer 独立于 TTS 主模型，可单独加载，显存占用较小。
- 编码结果为离散 token 序列，可用于后续语言模型训练。
- 支持多种输入格式：文件路径、URL、numpy 数组、dict/list 批量输入。

---

## finetuning/ — 微调流程

对 Base 模型进行单说话人微调，将目标音色"烧入"模型，实现不需要参考音频的定制化发音。

**文件列表：**

| 文件 | 用途 |
|---|---|
| `README.md` | 完整微调流程说明 |
| `prepare_data.py` | 将原始 JSONL 转换为含 `audio_codes` 的训练数据 |
| `sft_12hz.py` | 执行 SFT 微调训练 |
| `dataset.py` | 数据集类定义 |

**完整流程（四步）：**

```bash
# 1. 准备原始 JSONL（每行含 audio / text / ref_audio）

# 2. 提取 audio codes
python finetuning/prepare_data.py \
  --device cuda:0 \
  --tokenizer_model_path Qwen/Qwen3-TTS-Tokenizer-12Hz \
  --input_jsonl train_raw.jsonl \
  --output_jsonl train_with_codes.jsonl

# 3. 微调训练
python finetuning/sft_12hz.py \
  --init_model_path Qwen/Qwen3-TTS-12Hz-1.7B-Base \
  --output_model_path output \
  --train_jsonl train_with_codes.jsonl \
  --batch_size 32 \
  --lr 2e-6 \
  --num_epochs 10 \
  --speaker_name my_speaker

# 4. 推理测试（使用微调后的 checkpoint）
```

**注意事项：**
- 目前仅支持**单说话人**微调，多说话人将在未来版本支持。
- 强烈建议所有训练样本使用**同一个** `ref_audio`，有助于说话人一致性。
- 参考音频（`ref_audio`）应与目标说话人一致且音质干净。
- 学习率过高可能导致模型过拟合，推荐从 `2e-6` 开始尝试。
- checkpoint 按 epoch 存储：`output/checkpoint-epoch-0`, `output/checkpoint-epoch-1`...

---

## models/ — 本地模型文件

存放通过 `download_model.py` 下载到本地的模型权重文件。目录结构示例：

```
models/
└── Qwen/
    └── Qwen3-TTS-12Hz-1.7B-Base/
        ├── config.json
        ├── tokenizer_config.json
        ├── model.safetensors (或多个分片)
        └── ...
```

**注意事项：**
- 在脚本中使用本地模型时，将 `model_name` 或 `MODEL_PATH` 设为该目录的**绝对路径**。
- 不要删除或移动模型目录下的 `.json` 配置文件，否则模型无法加载。
- 如需节省空间，不同模型可共用同一个 Tokenizer（`Qwen3-TTS-Tokenizer-12Hz`）。

---

## qwen_tts/ — 核心 Python 包

项目的核心代码库，安装 `pip install -e .` 后即可从任意位置 `from qwen_tts import ...` 导入。

**主要导出：**

```python
from qwen_tts import Qwen3TTSModel      # 主模型类（TTS 推理）
from qwen_tts import Qwen3TTSTokenizer  # 音频 Tokenizer
```

**主要 API：**

| 方法 | 适用模型 | 说明 |
|---|---|---|
| `Qwen3TTSModel.from_pretrained(path, ...)` | 全部 | 加载模型 |
| `model.generate_custom_voice(text, language, speaker, instruct)` | CustomVoice | 内置音色合成 |
| `model.generate_voice_design(text, language, instruct)` | VoiceDesign | 声音设计合成 |
| `model.generate_voice_clone(text, language, ref_audio, ref_text)` | Base | 声音克隆合成 |
| `model.create_voice_clone_prompt(ref_audio, ref_text)` | Base | 预构建克隆提示缓存 |
| `model.get_supported_speakers()` | CustomVoice | 查询支持的音色列表 |
| `model.get_supported_languages()` | CustomVoice | 查询支持的语言列表 |
| `tokenizer.encode(audio)` | Tokenizer | 音频 → token 序列 |
| `tokenizer.decode(codes)` | Tokenizer | token 序列 → 音频 |

**注意事项：**
- 不建议直接修改 `qwen_tts/` 内部文件，除非进行二次开发。
- 使用 `device_map="cuda:0"` 指定 GPU，或 `"cpu"` 使用 CPU（速度较慢）。
- `dtype=torch.bfloat16` 为推荐精度，FlashAttention 2 要求 `float16` 或 `bfloat16`。

---

## assets/ — 资源文件

存放项目附带的静态资源，当前包含一个 PDF 文件（可能为论文或文档）。

**注意事项：** 此目录为只读参考资源，不影响代码运行。

---

## 典型使用流程图

### 场景一：课程视频中文配音

```
原始英文课程视频（.mp4 / .m4a）
    │
    ├─ md.py ──────────────────── Whisper 转录 → text.md（带时间戳）
    │
    ├─ transapi.py ─────────────── 翻译 → 中英对照.md
    │
    └─ clone_and_synthesize.py ─── 克隆+配音 → final_course.wav
```

### 场景二：自定义音色合成

```
指定音色名（Vivian / Ryan / ...）
    │
    └─ examples/test_model_12hz_custom_voice.py
       或直接调用 model.generate_custom_voice(...)
       → output.wav
```

### 场景三：声音克隆（使用已有参考音频）

```
参考音频（3~10 秒）+ 参考文本
    │
    └─ examples/test_model_12hz_base.py
       或 clone_and_synthesize.py
       → cloned_output.wav
```

### 场景四：微调自定义说话人

```
录音数据（音频 + 文本标注）
    │
    ├─ finetuning/prepare_data.py ──── 提取 audio codes
    │
    └─ finetuning/sft_12hz.py ──────── 微调 → checkpoint/
                                        ↓
                                   generate_custom_voice(speaker="my_speaker")
```

---

## 常见问题

**Q: 运行时提示 `CUDA out of memory`？**  
A: 尝试：(1) 将 `dtype` 改为 `torch.float16`；(2) 安装 FlashAttention 2；(3) 减小批量大小；(4) 换用 0.6B 模型。

**Q: 克隆音色与参考音频差异很大？**  
A: 检查参考音频质量（无噪声、无背景音乐）、参考文本是否与音频内容严格对应，并尝试使用 ICL 模式（`x_vector_only_mode=False`）。

**Q: `transapi.py` 翻译出现 `[翻译缺失]`？**  
A: 减小 `CHUNK_SIZE`（如改为 1），或检查 API 返回的翻译结果格式是否含时间戳。

**Q: `md.py` 提示找不到 ffmpeg？**  
A: 安装 ffmpeg 并将其 `bin` 目录加入系统 PATH，或在脚本中通过 `os.environ["PATH"]` 手动添加。

**Q: 如何使用 DashScope API 而非本地模型？**  
A: 参考 README.md 中的 DashScope API 章节，使用阿里云 API Key 调用云端服务，无需本地 GPU。

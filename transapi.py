import whisper
import os
import requests
from datetime import timedelta

# ============ 配置区域 ============

output_md = "斯坦福llm01_中英对照.md"


# Whisper 配置
model_name = "small"
language = "en"

# 通义千问 API 配置
LLM_API_KEY = "YOUR_API_KEY"
LLM_API_URL = "https://..."
LLM_MODEL = "model_name"  # 官方的名称是这个，不是 qwen3.7-plus

# 翻译配置
CHUNK_SIZE = 3  # 每批翻译的段落数


# ==================================


def format_timestamp(seconds):
    """时间戳格式化"""
    td = timedelta(seconds=seconds)
    hours = td.seconds // 3600
    minutes = (td.seconds % 3600) // 60
    secs = td.seconds % 60
    millis = int(td.microseconds / 1000)
    return f"{hours:02d}:{minutes:02d}:{secs:02d},{millis:03d}"


def call_llm(messages):
    """调用通义千问 API"""
    headers = {
        "Authorization": f"Bearer {LLM_API_KEY}",
        "Content-Type": "application/json"
    }
    data = {
        "model": LLM_MODEL,
        "messages": messages,
        "temperature": 0.3,
    }


    response = requests.post(LLM_API_URL, headers=headers, json=data, timeout=120)

    if response.status_code != 200:
        print(f"  API 错误 {response.status_code}：{response.text}")
        raise Exception(f"API 返回错误: {response.status_code}")

    return response.json()["choices"][0]["message"]["content"]

def read_text_file(file_path):
    print(f'读取{file_path}')
    segments = []
    with open(file_path,'r',encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            if not line.startswith("|"):
                continue
            if "| # |" in line:
                continue
            if "---" in line:
                continue

            parts = [p.strip() for p in line.split("|") if p.strip()]

            if len(parts) >= 5:
                try:
                    start_time = parts[1]
                    end_time = parts[2]
                    text = parts[-1]

                    segments.append({
                        "start": len(segments),
                        "end": len(segments) + 1,
                        "start_time": start_time,
                        "end_time": end_time,
                        "text": text
                    })

                except:
                    pass

    print( f"读取完成，共{len(segments)} 段")
    return segments

def translate_segments(segments):
    """分批翻译所有段落"""
    print(f"\n🤖 开始用 {LLM_MODEL} 翻译（每批 {CHUNK_SIZE} 段）...")
    translated = []
    total_batches = (len(segments) + CHUNK_SIZE - 1) // CHUNK_SIZE

    for i in range(0, len(segments), CHUNK_SIZE):
        batch = segments[i:i + CHUNK_SIZE]
        batch_num = i // CHUNK_SIZE + 1

        # 拼接原文
        original_text = "\n".join(
            f"[{s.get('start_time', format_timestamp(s['start']))}] "
            f"{s['text'].strip()}"
            for s in batch
        )

        print(f"  翻译第 {batch_num}/{total_batches} 批...", end=" ")

        try:
            messages = [
                {
                    "role": "system",
                    "content": """你是专业翻译。

                    要求：
                    1. 每一行必须单独翻译
                    2. 严格保留输入中的时间戳
                    3. 不允许合并句子
                    4. 输出行数必须与输入完全一致
                    5. 不允许遗漏任何一行
                    6. 仅输出翻译结果

                    格式示例：

                    输入：
                    [00:00:01,000] hello
                    [00:00:02,000] world

                    输出：
                    [00:00:01,000] 你好
                    [00:00:02,000] 世界
                    """
                },
                {"role": "user", "content": f"翻译以下内容：\n\n{original_text}"}
            ]

            response = call_llm(messages)
            print(response)

            # 解析翻译结果
            lines = response.strip().split("\n")
            translated_map = {}
            for line in lines:
                line = line.strip()

                if line.startswith('[') and ']' in line:
                    ts, zh = line.split(']', 1)
                    ts = ts + ']'
                    zh = zh.strip()

                    translated_map[ts] = zh

            for seg in batch:
                ts = (
                    f"[{seg['start_time']}]"
                    if seg.get("start_time")
                    else f"[{format_timestamp(seg['start'])}]"
                )
                zh = translated_map.get(ts,  "[翻译缺失]")

                translated.append({
                    "start": seg["start"],
                    "end": seg["end"],
                    "start_time":seg.get("start_time"),
                    "end_time":seg.get("end_time"),
                    "original": seg["text"].strip(),
                    "translated": zh
                })
            print("✅")

        except Exception as e:
            print(f"❌ {e}")
            for seg in batch:
                translated.append({
                    "start": seg["start"],
                    "end": seg["end"],
                    "original": seg["text"].strip(),
                    "translated": "[翻译失败]"
                })

    return translated


def generate_md(translated_segments, duration, output_path,source_file):
    """生成中英对照 MD 文件"""
    md_lines = []

    # 头部
    md_lines.append("# 课程配音稿（中英对照）")
    md_lines.append("")
    md_lines.append(f"**源文件**：`{os.path.basename(source_file)}`")
    md_lines.append(f"**总时长**：{format_timestamp(duration)}（{duration:.1f} 秒）")
    md_lines.append(f"**段落数**：{len(translated_segments)}")
    md_lines.append(f"**转录**：Whisper {model_name}  |  **翻译**：{LLM_MODEL}")
    md_lines.append("")
    md_lines.append("---")
    md_lines.append("")

    # 中英对照表格
    md_lines.append("## 🎙️ 分段配音稿（中英对照）")
    md_lines.append("")
    md_lines.append("| # | 时间 | 英文原文 | 中文翻译 |")
    md_lines.append("|:-:|:-----|:---------|:---------|")

    for i, seg in enumerate(translated_segments, 1):
        if seg.get("start_time"):
            time_range = (f"{seg['start_time']} - {seg['end_time']}")
        else:
            time_range = (f"{format_timestamp(seg['start'])} - {format_timestamp(seg['end'])}")

        en = seg["original"].replace("|", "\\|")
        zh = seg["translated"].replace("|", "\\|")
        md_lines.append(f"| {i} | {time_range} | {en} | {zh} |")

    md_lines.append("")
    md_lines.append("---")
    md_lines.append("")

    # 纯中文配音文本
    md_lines.append("## 🎬 中文配音文本")
    md_lines.append("")

    for seg in translated_segments:
        md_lines.append(seg["translated"])

    md_lines.append("")
    md_lines.append("---")
    md_lines.append("")

    # 纯英文原文
    md_lines.append("## 📖 英文原文")
    md_lines.append("")
    for seg in translated_segments:
        md_lines.append(seg["original"])

    # 写入文件
    with open(output_path, "w", encoding="utf-8") as f:
        f.write("\n".join(md_lines))

    print(f"\n✅ 中英对照配音稿已生成：{output_path}")


# ============ 主程序 ============
if __name__ == "__main__":
    print("\n请选择输入模式：")
    print("1. 音频文件")
    print("2. 文本文件")
    choice = input("\n请输入 1 或 2：").strip()

#audio
    if choice == "1":

            while True:
                audio_path = input("请输入音频文件路径：").strip()
                if os.path.exists(audio_path):
                    break
                print("文件不存在，请重新输入")

            source_file = audio_path
            print(f"\n📥 加载 Whisper {model_name} 模型...")
            model = whisper.load_model(model_name)
            print("🎙️ 转录中...")
            result = model.transcribe(
                audio_path,
                language=language,
                word_timestamps=False
            )

            segments = result["segments"]
            duration = (
                segments[-1]["end"]
                if segments else 0
            )


    #text
    elif choice == "2":
            while True:
                text_path = input("请输入文本文件路径：").strip()

                if os.path.exists(text_path):
                    break

                print("文件不存在，请重新输入")

            segments = read_text_file(text_path)
            duration = len(segments)
            source_file = text_path

    else:
        raise ValueError(
            "输入错误，请输入 1 或 2"
        )

    translated = translate_segments(segments)
    generate_md(
        translated,
        duration,
        output_md,
        source_file
    )
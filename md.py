import whisper
import os
from datetime import timedelta


audio_file = "text.m4a"
output_md = "text.md"
model = "small"
language = "en"                          # 语言代码


def format_timestamp(seconds):
    td = timedelta(seconds=seconds)
    hours = td.seconds//3600
    minutes = (td.seconds%3600)//60
    secs = td.seconds%60
    millis = int(td.microseconds/1000)
    return f'{hours:02d}:{minutes:02d}:{secs:02d},{millis:03d}'

def transcribe_to_md(audio_path,output_md,model_name,language):
    model = whisper.load_model(model_name)
    result = model.transcribe(
        audio_path,
        language=language,
        word_timestamps=False,  # 不需要逐词时间戳，减少处理时间
    )
    print("生成md文件")

    detected_language = result.get("language", "unknown")
    duration = result.get("duration", 0)  # 总时长（秒）
    segments = result.get("segments", [])
    full_text = result.get("text", "")

    md_lines = []
    md_lines.append(f"# 课程配音稿")
    md_lines.append(f"")
    md_lines.append(f"**源文件**：`{os.path.basename(audio_path)}`")
    md_lines.append(f"**识别语言**：{detected_language}")
    md_lines.append(f"**总时长**：{format_timestamp(duration)}（{duration:.1f} 秒）")
    md_lines.append(f"**生成模型**：Whisper {model_name}")
    md_lines.append(f"**总段落数**：{len(segments)}")
    md_lines.append(f"")
    md_lines.append(f"---")
    md_lines.append(f"")

    md_lines.append(f"## 📝 完整文本")
    md_lines.append(f"")
    md_lines.append(full_text.strip())
    md_lines.append(f"")
    md_lines.append(f"---")
    md_lines.append(f"")

    md_lines.append(f"## 🎙️ 分段配音稿（带时间戳）")
    md_lines.append(f"")
    md_lines.append(f"| # | 开始时间 | 结束时间 | 时长 | 文本内容 |")
    md_lines.append(f"|:-:|:---------|:---------|:-----|:---------|")

    for i, seg in enumerate(segments, 1):
        start = seg["start"]
        end = seg["end"]
        duration_seg = end - start
        text = seg["text"].strip().replace("|", "\\|")  # 转义表格中的竖线

        time_start = format_timestamp(start)
        time_end = format_timestamp(end)
        time_dur = f"{duration_seg:.1f}s"
        md_lines.append(f"| {i} | {time_start} | {time_end} | {time_dur} | {text} |")

    md_lines.append(f"")
    md_lines.append(f"---")
    md_lines.append(f"")

    # ============ 写入文件 ============
    with open(output_md, "w", encoding="utf-8") as f:
        f.write("\n".join(md_lines))

    print(f"✅ 配音稿已生成：{output_md}")
    return full_text


# ============ 主程序 ============
if __name__ == "__main__":
    full_text = transcribe_to_md(
        audio_file,
        output_md,
        model,
        language,
    )
    print(f"\n===== 转写预览（前 500 字）=====")
    print(full_text[:500])


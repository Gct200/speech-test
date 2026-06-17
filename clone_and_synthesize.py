# =========== clone_and_synthesize.py ============
import os
import warnings
import numpy as np
import soundfile as sf
import librosa
import re
import gc
import torch
from qwen_tts.inference.qwen3_tts_model import Qwen3TTSModel

os.environ["PATH"] += os.pathsep + r"D:\ffmpeg\bin"
warnings.filterwarnings("ignore")


# ============ 配置 ============
reference_audio = 'my_voice.wav'

reference_text = ("大家好，欢迎来到今天的课程。"
                "今天我们将学习 Transformer 和大语言模型。"
                "那么问题来了，为什么 Transformer 能够取代 RNN 呢？"
                "这一点非常重要。请大家特别注意后面的内容。")
output_dir = 'course_audio'
model_name = r'C:\Qwen3-TTS\models\Qwen\Qwen3-TTS-12Hz-1.7B-Base'
# ============================


def texts_from_md(md_file):
    with open(md_file, "r", encoding="utf-8") as f:
        content = f.read()

    start_marker = "## 🎬 中文配音文本"
    end_marker = "## 📖 英文原文"
    start = content.find(start_marker)
    end = content.find(end_marker)

    if start == -1:
        raise ValueError(f"未在 {md_file} 中找到「{start_marker}」章节")

    chinese_section = content[start + len(start_marker):end] if end != -1 else content[start + len(start_marker):]

    texts = []
    for line in chinese_section.strip().split("\n"):
        line = line.strip()
        if line and not line.startswith("#") and line != "---":
            texts.append(line)

    segments = []
    for line in content.strip().split('\n'):
        if not line.startswith("|"):
            continue
        if "| # |" in line:
            continue
        if "|:-:" in line:
            continue

        parts = [p.strip() for p in line.split("|") if p.strip()]

        if len(parts) >= 4:
            try:
                time_range = parts[1]
                chinese_text = parts[-1]
                match = re.match(r'(\d{2}:\d{2}:\d{2},\d{3})\s*-\s*(\d{2}:\d{2}:\d{2},\d{3})',time_range)
                if match:
                    start = match.group(1)
                    end = match.group(2)

                segments.append({
                    "start": start,
                    "end": end,
                    "text": chinese_text
                })
            except Exception:
                pass
    return segments


def format_time(seconds):
    m = int(seconds // 60)
    s = int(seconds % 60)
    return f"{m:02d}:{s:02d}"

def normalize_reference_audio(audio_path):
    audio, sr = sf.read(audio_path)
    peak = np.max(np.abs(audio))
    if peak > 0.95:
        audio = audio / peak * 0.95
        sf.write(audio_path, audio, sr)

class AutoDubbing:
    def __init__(self, model_name=model_name):
        print(f"📥 加载模型 {model_name}...")
        self.tts = Qwen3TTSModel.from_pretrained(model_name,torch_dtype =torch.float16,device_map='cuda' )
        print("✅ 模型已加载")


    def synthesize(self, text, output_path):

        result = self.tts.generate_voice_clone(
            text=text,
            language="Chinese",
            ref_audio=reference_audio,
            ref_text=reference_text,
            max_new_tokens=192,
        )
        audio_list, sample_rate = result
        # audio_list[0] 是 numpy array
        audio_array = audio_list[0]
        sf.write(output_path, audio_array, sample_rate)
        return len(audio_array) / sample_rate

    def batch_dub(self, texts, output_dir=output_dir):
        os.makedirs(output_dir, exist_ok=True)
        total = len(texts)
        total_duration = 0
        results = []

        print(f"\n🎬 开始批量配音（共 {total} 段）")
        print("-" * 50)

        for i, text in enumerate(texts):
            filename = f"segment_{i + 1:03d}.wav"
            output_path = os.path.join(output_dir, filename)
            preview = text[:40] + "..." if len(text) > 40 else text
            print(f"[{i + 1:3d}/{total}] {preview}", end=" ")

            try:
                duration = self.synthesize(text, output_path)
                if i % 50==0:
                    gc.collect()
                    torch.cuda.empty_cache()

                total_duration += duration
                results.append({
                    "index": i + 1,
                    "file": filename,
                    "text": text,
                    "duration": duration
                })
                print(f"✅ {format_time(duration)}")



            except Exception as e:
                print(f"❌ {e}")

        self._save_report(results, output_dir, total_duration)
        return results

    def _save_report(self, results, output_dir, total_duration):
        report_path = os.path.join(output_dir, "配音报告.md")
        with open(report_path, "w", encoding="utf-8") as f:
            f.write("# 课程配音报告\n\n")
            f.write(f"- **总片段数**：{len(results)}\n")
            f.write(f"- **总时长**：{format_time(total_duration)}\n")
            f.write(f"- **参考音频**：{reference_audio}\n")
            f.write(f"- **模型**：Qwen3-TTS-1.7B\n")
            f.write("\n---\n\n")
            f.write("## 配音清单\n\n")
            f.write("| 序号 | 文件名 | 时长 | 文本内容 |\n")
            f.write("|:---:|:---|:---|:---|\n")
            for r in results:
                text_preview = r["text"][:30] + "..." if len(r["text"]) > 30 else r["text"]
                f.write(f"| {r['index']} | {r['file']} | {format_time(r['duration'])} | {text_preview} |\n")
        print(f"\n📋 配音报告：{report_path}")

def time_to_seconds(ts):
    hms, ms = ts.split(",")
    h, m, s = map(int, hms.split(":"))
    return h * 3600 + m * 60 + s + int(ms) / 1000

def merge_with_timeline(results,segments,output_dir,output_file="final_course.wav"):
    print("\n🎞️ 开始按时间轴合成...")
    sr = 24000  # Qwen3-TTS 默认采样率
    # 计算总时长
    total_duration = max(
        time_to_seconds(seg["end"])
        for seg in segments
    )

    total_samples = int(total_duration * sr)
    final_audio = np.zeros(total_samples,dtype=np.float32)

    for result, seg in zip(results, segments):
        wav_path = os.path.join(output_dir, result["file"])
        if not os.path.exists(wav_path):
            continue

        audio, wav_sr = sf.read(wav_path)
        target_duration = (time_to_seconds(seg['end'])-time_to_seconds(seg['start']))
        audio = fit_audio_length(audio,wav_sr,target_duration)

        if wav_sr != sr:
            print(f"采样率不一致: {wav_path}")
            continue

        fade_len = int(sr * 0.03)

        if len(audio) > fade_len:
            fade_out = np.linspace(
                1.0,
                0.0,
                fade_len
            )

            audio[-fade_len:] *= fade_out

        target_len = int(target_duration * sr)

        if len(audio) > target_len:
            audio = audio[:target_len]

        start_sec = time_to_seconds(seg["start"])
        start_sample = int(start_sec * sr)
        end_sample = start_sample + len(audio)

        if end_sample > len(final_audio):
            end_sample = len(final_audio)
            audio = audio[:end_sample - start_sample]

        segment = final_audio[start_sample:end_sample]

        mix = segment + audio

        mix = np.clip(mix,-1.0,1.0)

        final_audio[start_sample:end_sample] = mix



    output_path = os.path.join(output_dir,output_file)
    sf.write(output_path,final_audio,sr)
    print(f"✅ 已输出：{output_path}")

def fit_audio_length(audio,sr,target_duration):
    current_duration = len(audio) / sr

    stretch_rate = current_duration / target_duration
    stretch_rate = np.clip(stretch_rate, 0.8, 1.25)
    if 0.95 <= stretch_rate <= 1.05:
        return audio

    stretched = librosa.effects.time_stretch(audio.astype(np.float32),rate=stretch_rate)
    return stretched

# ============ 主程序 ============
if __name__ == "__main__":
    md_file = input('输入文本：').strip()
    print("📖 读取文件...")
    segments = texts_from_md(md_file)
    texts = [seg["text"] for seg in segments]

    print(f"✅ 提取到 {len(texts)} 段中文文本")
    for i, t in enumerate(texts[:3]):
        print(f"  [{i + 1}] {t[:60]}...")

    if not os.path.exists(reference_audio):
        print(f"\n❌ 参考音频不存在：{reference_audio}")
        exit(1)

    normalize_reference_audio(reference_audio)
    print(f"\n🎤 参考音频：{reference_audio}")

    print("\n" + "=" * 50)
    input("按 Enter 开始批量配音...")

    normalize_reference_audio(reference_audio)
    dubbing = AutoDubbing(model_name=model_name)
    results = dubbing.batch_dub(texts, output_dir)
    merge_with_timeline(results, segments, output_dir)
    total_duration = sum(r["duration"] for r in results)
    print("\n" + "=" * 50)
    print(f"✅ 配音全部完成！")
    print(f"   片段数：{len(results)}")
    print(f"   总时长：{format_time(total_duration)}")
    print(f"   输出目录：{output_dir}/")
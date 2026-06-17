from modelscope import snapshot_download

model_dir = snapshot_download(
    'Qwen/Qwen3-TTS-12Hz-1.7B-CustomVoice',
    cache_dir='./models'
)

print(model_dir)
import warnings
warnings.filterwarnings("ignore", category=UserWarning)
warnings.filterwarnings("ignore", category=FutureWarning)


import os

ffmpeg_path = os.path.join(".venv", "ffmpeg", "bin")
os.environ["PATH"] += os.pathsep + os.path.abspath(ffmpeg_path)

import subprocess
print(subprocess.run(["ffmpeg", "-version"], capture_output=True).stdout.decode())

WHISPER_key = os.getenv("OPENAI_API_KEY")

print(f"My API Key is: {WHISPER_key}")

import whisper
# Load Whisper Model
model = whisper.load_model("base")

# Transcribe Audio
result = model.transcribe("fireship.mp3")  # Ensure this file is in the same directory
print("Transcription Result:")
print(result["text"])
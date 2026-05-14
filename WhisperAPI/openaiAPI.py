import openai
import os

openai.api_key = os.getenv("OPENAI_API_KEY")

audio_file = open("fireship.mp3", "rb")
response = openai.audio.transcriptions.create(
    model="whisper-1",
    file=audio_file,
    response_format="text"  # Optional: "text" returns raw text; remove for JSON response
)

print(response)

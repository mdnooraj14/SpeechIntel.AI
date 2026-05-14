from fastapi import FastAPI, UploadFile
from fastapi.responses import HTMLResponse
import whisper
from pyannote.audio import Pipeline
import torch
import os
import tempfile
import torchaudio

app = FastAPI()

# Load Whisper model for transcription
whisper_model = whisper.load_model("base")

# Load diarization model from local directory
pipeline_path = "diarization_model/pipeline.pkl"
pipeline = torch.load(pipeline_path)

pipeline.to(torch.device('cuda' if torch.cuda.is_available() else 'cpu'))

UPLOAD_FOLDER = 'uploads/'
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

@app.get("/", response_class=HTMLResponse)
async def main():
    return """
    <html>
        <body>
            <h1>Upload an Audio File for Transcription and Diarization</h1>
            <form action="/" method="post" enctype="multipart/form-data">
                <input type="file" name="audio">
                <button type="submit">Transcribe & Diarize</button>
            </form>
        </body>
    </html>
    """

@app.post("/")
async def upload_audio(audio: UploadFile):
    try:
        # Save uploaded file
        filepath = os.path.join(UPLOAD_FOLDER, audio.filename)
        with open(filepath, "wb") as buffer:
            buffer.write(audio.file.read())

        # Perform Diarization
        diarization_result = pipeline(filepath)
        
        # Debug: Print diarization results
        if diarization_result:
            print("Diarization Segments:")
            for segment, _, label in diarization_result.itertracks(yield_label=True):
                print(f"Start: {segment.start:.2f}, End: {segment.end:.2f}, Speaker: {label}")
        else:
            print("Diarization returned no segments.")
        
        # Perform Transcription
        transcription_result = whisper_model.transcribe(filepath)
        transcription_text = transcription_result['text']
        print(f"Transcription Text: {transcription_text}")

        # Combine Results
        if diarization_result and transcription_text:
            diarized_transcription = align_transcription(diarization_result, transcription_text)
        else:
            diarized_transcription = "[No diarization/transcription output]"

        return HTMLResponse(content=f"""
            <h1>Transcription and Diarization Result</h1>
            <pre>{diarized_transcription}</pre>
            """)
    
    except Exception as e:
        return HTMLResponse(content=f"<h1>Error:</h1> <pre>{str(e)}</pre>")

# Updated align_transcription to handle diarization correctly
def align_transcription(diarization_result, transcription_text):
    output = []
    segments = transcription_text.split(". ")

    # Use itersegments() to extract start/end times correctly
    for segment, (start, end) in zip(segments, diarization_result.itersegments()):
        output.append(f"[{start:.2f}s - {end:.2f}s] {segment.strip()}")

    return "\n".join(output)

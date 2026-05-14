import os
from fastapi import FastAPI, UploadFile
from fastapi.responses import HTMLResponse
import whisper

app = FastAPI()

whisper_model = whisper.load_model("base")

UPLOAD_FOLDER = 'uploads/'
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

@app.get("/", response_class=HTMLResponse)
async def main():
    return """
    <html>
        <body>
            <h1>Upload an Audio File for Transcription</h1>
            <form action="/" method="post" enctype="multipart/form-data">
                <input type="file" name="audio">
                <button type="submit">Transcribe</button>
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

        # Perform Transcription
        transcription_result = whisper_model.transcribe(filepath)
        transcription_text = transcription_result['text']

        return HTMLResponse(content=f"""
            <h1>Transcription Result</h1>
            <pre>{transcription_text}</pre>
            """)
    
    except Exception as e:
        return HTMLResponse(content=f"<h1>Error:</h1> <pre>{str(e)}</pre>")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000)

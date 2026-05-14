import os
from flask import Flask, request, render_template, redirect
import whisper
from werkzeug.utils import secure_filename

app = Flask(__name__)
UPLOAD_FOLDER = 'uploads/'
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

# Add FFmpeg to PATH dynamically
ffmpeg_path = os.path.join(".venv", "ffmpeg", "bin")
os.environ["PATH"] += os.pathsep + os.path.abspath(ffmpeg_path)

model = whisper.load_model("base")

os.makedirs(UPLOAD_FOLDER, exist_ok=True)

ALLOWED_EXTENSIONS = {'mp3', 'wav', 'ogg'}

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        if 'audio' not in request.files:
            return redirect(request.url)
        audio_file = request.files['audio']
        if audio_file.filename == '':
            return redirect(request.url)
        if audio_file and allowed_file(audio_file.filename):
            filename = secure_filename(audio_file.filename)
            filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
            audio_file.save(filepath)

            try:
                result = model.transcribe(filepath)
                transcription = result['text']
            except Exception as e:
                transcription = f"Error: {str(e)}"

            return render_template('index.html', transcription=transcription)

    return render_template('index.html', transcription=None)

if __name__ == '__main__':
    app.run(debug=True)

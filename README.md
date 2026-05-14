# SpeechIntel.AI 🎙️

SpeechIntel.AI is a production-grade, AI-powered speech transcription and analysis platform. It leverages state-of-the-art models like OpenAI's Whisper for high-accuracy transcription and PyAnnote for speaker diarization, all wrapped in a modern, responsive web interface.

## 🚀 Architecture Overview

The project is built using a decoupled microservices architecture:

- **Frontend**: A modern Next.js 15 application using Tailwind CSS and ShadCN UI for a premium, interactive user experience.
- **Backend**: A high-performance FastAPI service that manages the AI pipeline, file processing, and API orchestration.
- **Whisper API Service**: A dedicated service for local Whisper inference, supporting both CPU and GPU acceleration.
- **Processing Pipeline**: Uses FFmpeg for robust audio preprocessing and format conversion.

## 🛠️ Tech Stack

- **Frontend**: Next.js, TypeScript, Tailwind CSS, Lucide React, Axios.
- **Backend**: FastAPI, Python 3.10+, Uvicorn, Pydantic.
- **AI/ML**: OpenAI Whisper (Local Inference), PyAnnote Audio (Diarization).
- **Processing**: FFmpeg, SoundFile, Librosa.

## 📂 Folder Structure

```text
SpeechIntel.AI/
├── backend/                # FastAPI Application
│   ├── app/
│   │   ├── api/            # API Routes (Transcription, Summary, etc.)
│   │   ├── services/       # Core Business Logic (Audio, LLM, Whisper)
│   │   └── models/         # Pydantic Schemas
│   └── main.py             # Entry point
├── frontend/               # Next.js Application
│   ├── src/
│   │   ├── components/     # UI Components (Uploader, Viewer)
│   │   └── app/            # Next.js App Router
├── WhisperAPI/             # Local Whisper Inference Service
├── uploads/                # Temporary Audio Storage (Ignored by Git)
├── .gitignore              # Project-wide Git rules
└── README.md               # Documentation
```

## ⚙️ Installation

### Prerequisites
- Python 3.10+
- Node.js 18+
- FFmpeg installed and in PATH

### Backend Setup
1. Navigate to `backend/`
2. Create a virtual environment: `python -m venv venv`
3. Activate: `venv\Scripts\activate` (Windows)
4. Install dependencies: `pip install -r requirements.txt`
5. Create `.env` from template and add your API keys.

### Frontend Setup
1. Navigate to `frontend/`
2. Install dependencies: `npm install`
3. Run development server: `npm run dev`

## 🔄 API Workflow

1. **Upload**: User uploads an audio file via the Next.js frontend.
2. **Preprocessing**: Backend uses FFmpeg to normalize audio to 16kHz mono WAV.
3. **Transcription**: Audio is sent to the Whisper service for local inference.
4. **Diarization**: (Optional) PyAnnote identifies different speakers.
5. **Post-processing**: LLM summarizes the transcript and identifies key action items.
6. **Delivery**: Structured JSON results are sent back to the frontend for display.

## 🧠 Core Technologies Explained

- **Whisper**: Developed by OpenAI, it is a general-purpose speech recognition model. We use local inference to ensure data privacy and low latency.
- **FastAPI**: A modern, fast (high-performance) web framework for building APIs with Python 3.8+ based on standard Python type hints.
- **Next.js**: The React Framework for the Web, providing server-side rendering and efficient routing.
- **FFmpeg**: The leading multimedia framework, used here to ensure audio files are in the correct format for AI processing.

## 🔮 Future Improvements

- [ ] Real-time streaming transcription.
- [ ] Multi-language support with automatic detection.
- [ ] Advanced RAG-based chat over transcripts.
- [ ] Export to PDF, DOCX, and Subtitles (SRT/VTT).
- [ ] Enterprise-grade Auth (Auth0/NextAuth).

## 🤝 Contribution

Contributions are welcome! Please feel free to submit a Pull Request.

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

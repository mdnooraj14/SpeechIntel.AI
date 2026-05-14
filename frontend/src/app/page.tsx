"use client";

import React, { useState } from "react";
import AudioUploader from "@/components/AudioUploader";
import TranscriptViewer from "@/components/TranscriptViewer";
import { Mic2 } from "lucide-react";

export default function Home() {
  const [transcriptData, setTranscriptData] = useState<any>(null);

  return (
    <main className="min-h-screen bg-[#f8fafc] pb-20">
      {/* Header */}
      <header className="bg-white border-b border-gray-200 sticky top-0 z-10">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 h-16 flex items-center justify-between">
          <div className="flex items-center space-x-2 text-indigo-600">
            <Mic2 className="w-6 h-6" />
            <span className="font-bold text-xl tracking-tight text-gray-900">SpeechIntel.AI</span>
          </div>
          <nav>
            <button
              onClick={() => setTranscriptData(null)}
              className="text-sm font-medium text-gray-600 hover:text-gray-900 transition-colors"
            >
              New Upload
            </button>
          </nav>
        </div>
      </header>

      {/* Main Content */}
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 pt-12">
        {!transcriptData ? (
          <div className="text-center">
            <h1 className="text-4xl font-extrabold text-gray-900 tracking-tight sm:text-5xl">
              Speech to <span className="text-transparent bg-clip-text bg-gradient-to-r from-indigo-600 to-blue-500">Intelligence</span>
            </h1>
            <p className="mt-4 text-lg text-gray-500 max-w-2xl mx-auto">
              Upload your audio files to get highly accurate transcriptions, speaker diarization, and AI-powered meeting summaries instantly.
            </p>
            
            <AudioUploader onUploadSuccess={(data) => setTranscriptData(data)} />
          </div>
        ) : (
          <div className="animate-in fade-in slide-in-from-bottom-4 duration-500">
            <div className="flex items-center justify-between mb-8">
              <h2 className="text-2xl font-bold text-gray-900">Analysis Results</h2>
              <span className="px-3 py-1 bg-green-100 text-green-800 rounded-full text-xs font-medium">
                Processing Complete
              </span>
            </div>
            
            <TranscriptViewer transcriptData={transcriptData} />
          </div>
        )}
      </div>
    </main>
  );
}

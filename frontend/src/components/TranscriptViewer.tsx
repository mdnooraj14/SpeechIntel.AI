"use client";

import React, { useState } from "react";
import axios from "axios";
import { Loader2, FileText, Download, Sparkles } from "lucide-react";

interface TranscriptViewerProps {
  transcriptData: {
    id: int;
    filename: string;
    full_text: string;
    diarized_text: string;
  };
}

export default function TranscriptViewer({ transcriptData }: TranscriptViewerProps) {
  const [summary, setSummary] = useState<string | null>(null);
  const [isGenerating, setIsGenerating] = useState(false);
  const [activeTab, setActiveTab] = useState<"diarized" | "full">("diarized");

  const generateSummary = async () => {
    setIsGenerating(true);
    try {
      const response = await axios.post("http://localhost:8000/api/v1/summary/generate", {
        transcript_id: transcriptData.id
      });
      setSummary(response.data.content);
    } catch (err) {
      console.error(err);
      alert("Failed to generate summary.");
    } finally {
      setIsGenerating(false);
    }
  };

  return (
    <div className="w-full max-w-5xl mx-auto mt-8 grid grid-cols-1 lg:grid-cols-3 gap-8">
      
      {/* Transcript Column */}
      <div className="lg:col-span-2 bg-white rounded-xl shadow-sm border border-gray-200 overflow-hidden">
        <div className="flex border-b border-gray-200 bg-gray-50">
          <button
            className={`flex-1 py-3 px-4 text-sm font-medium transition-colors ${
              activeTab === "diarized" ? "text-blue-600 border-b-2 border-blue-600 bg-white" : "text-gray-500 hover:text-gray-700"
            }`}
            onClick={() => setActiveTab("diarized")}
          >
            Speaker Diarized
          </button>
          <button
            className={`flex-1 py-3 px-4 text-sm font-medium transition-colors ${
              activeTab === "full" ? "text-blue-600 border-b-2 border-blue-600 bg-white" : "text-gray-500 hover:text-gray-700"
            }`}
            onClick={() => setActiveTab("full")}
          >
            Raw Transcript
          </button>
        </div>
        
        <div className="p-6 h-[600px] overflow-y-auto whitespace-pre-wrap text-gray-700 font-sans leading-relaxed">
          {activeTab === "diarized" 
            ? (transcriptData.diarized_text || "No diarization available.") 
            : transcriptData.full_text}
        </div>
      </div>

      {/* AI Intelligence Column */}
      <div className="space-y-6">
        <div className="bg-gradient-to-br from-indigo-50 to-blue-50 rounded-xl p-6 border border-blue-100 shadow-sm">
          <div className="flex items-center space-x-2 mb-4 text-indigo-700">
            <Sparkles className="w-5 h-5" />
            <h3 className="font-semibold">AI Intelligence</h3>
          </div>
          
          <p className="text-sm text-indigo-800/80 mb-4">
            Generate clinical SOAP notes or meeting summaries from this transcript using Google Gemini.
          </p>
          
          <button
            onClick={generateSummary}
            disabled={isGenerating}
            className="w-full py-2.5 bg-indigo-600 hover:bg-indigo-700 text-white rounded-lg transition-colors flex items-center justify-center space-x-2 disabled:opacity-50"
          >
            {isGenerating ? (
              <>
                <Loader2 className="w-4 h-4 animate-spin" />
                <span>Analyzing...</span>
              </>
            ) : (
              <span>Generate Summary</span>
            )}
          </button>
        </div>

        {summary && (
          <div className="bg-white rounded-xl shadow-sm border border-gray-200 overflow-hidden flex flex-col h-[400px]">
            <div className="p-4 border-b border-gray-100 bg-gray-50 flex items-center justify-between">
              <div className="flex items-center space-x-2 text-gray-800 font-medium">
                <FileText className="w-4 h-4 text-gray-500" />
                <span>SOAP Note / Summary</span>
              </div>
            </div>
            <div className="p-4 overflow-y-auto flex-1 text-sm text-gray-700 whitespace-pre-wrap">
              {summary}
            </div>
          </div>
        )}
      </div>

    </div>
  );
}

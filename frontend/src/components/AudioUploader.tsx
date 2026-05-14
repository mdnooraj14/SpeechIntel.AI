"use client";

import React, { useState, useRef } from "react";
import { UploadCloud, FileAudio, Loader2 } from "lucide-react";
import axios from "axios";

interface AudioUploaderProps {
  onUploadSuccess: (data: any) => void;
}

export default function AudioUploader({ onUploadSuccess }: AudioUploaderProps) {
  const [isDragging, setIsDragging] = useState(false);
  const [file, setFile] = useState<File | null>(null);
  const [isUploading, setIsUploading] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const fileInputRef = useRef<HTMLInputElement>(null);

  const handleDragOver = (e: React.DragEvent) => {
    e.preventDefault();
    setIsDragging(true);
  };

  const handleDragLeave = () => {
    setIsDragging(false);
  };

  const handleDrop = (e: React.DragEvent) => {
    e.preventDefault();
    setIsDragging(false);
    if (e.dataTransfer.files && e.dataTransfer.files.length > 0) {
      handleFileSelection(e.dataTransfer.files[0]);
    }
  };

  const handleFileChange = (e: React.ChangeEvent<HTMLInputElement>) => {
    if (e.target.files && e.target.files.length > 0) {
      handleFileSelection(e.target.files[0]);
    }
  };

  const handleFileSelection = (selectedFile: File) => {
    if (selectedFile.type.startsWith("audio/") || selectedFile.type === "video/mp4") {
      setFile(selectedFile);
      setError(null);
    } else {
      setError("Please select a valid audio file.");
      setFile(null);
    }
  };

  const uploadFile = async () => {
    if (!file) return;

    setIsUploading(true);
    setError(null);

    const formData = new FormData();
    formData.append("file", file);

    try {
      // Points to our FastAPI backend
      const response = await axios.post("http://localhost:8000/api/v1/audio/transcribe", formData, {
        headers: {
          "Content-Type": "multipart/form-data",
        },
      });
      onUploadSuccess(response.data);
    } catch (err: any) {
      console.error(err);
      setError(err.response?.data?.detail || "An error occurred during upload and transcription.");
    } finally {
      setIsUploading(false);
    }
  };

  return (
    <div className="w-full max-w-2xl mx-auto mt-8">
      <div
        className={`border-2 border-dashed rounded-xl p-10 text-center transition-colors ${
          isDragging ? "border-blue-500 bg-blue-50" : "border-gray-300 hover:bg-gray-50"
        }`}
        onDragOver={handleDragOver}
        onDragLeave={handleDragLeave}
        onDrop={handleDrop}
        onClick={() => fileInputRef.current?.click()}
      >
        <input
          type="file"
          ref={fileInputRef}
          onChange={handleFileChange}
          accept="audio/*,video/mp4"
          className="hidden"
        />
        
        {file ? (
          <div className="flex flex-col items-center space-y-4">
            <FileAudio className="w-16 h-16 text-blue-500" />
            <div>
              <p className="font-medium text-gray-800">{file.name}</p>
              <p className="text-sm text-gray-500">{(file.size / (1024 * 1024)).toFixed(2)} MB</p>
            </div>
            
            <button
              onClick={(e) => {
                e.stopPropagation();
                uploadFile();
              }}
              disabled={isUploading}
              className="mt-4 px-6 py-2 bg-blue-600 text-white rounded-lg hover:bg-blue-700 disabled:opacity-50 flex items-center space-x-2 transition-colors"
            >
              {isUploading ? (
                <>
                  <Loader2 className="w-5 h-5 animate-spin" />
                  <span>Processing Audio...</span>
                </>
              ) : (
                <span>Transcribe & Diarize</span>
              )}
            </button>
          </div>
        ) : (
          <div className="flex flex-col items-center space-y-4 cursor-pointer">
            <UploadCloud className="w-16 h-16 text-gray-400" />
            <div>
              <p className="font-medium text-gray-800">Click or drag audio file to upload</p>
              <p className="text-sm text-gray-500 mt-1">Supports MP3, WAV, M4A, OGG</p>
            </div>
          </div>
        )}
      </div>
      
      {error && (
        <div className="mt-4 p-4 bg-red-50 text-red-600 rounded-lg text-sm text-center">
          {error}
        </div>
      )}
      
      {isUploading && (
        <div className="mt-6 space-y-2">
          <p className="text-center text-sm text-gray-600 animate-pulse">
            This might take a few minutes depending on the audio length and your hardware...
          </p>
        </div>
      )}
    </div>
  );
}

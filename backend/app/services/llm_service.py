import requests
from app.core.config import settings

class LLMService:
    def __init__(self):
        self.api_key = settings.GEMINI_API_KEY
        self.url = "https://generativelanguage.googleapis.com/v1beta/models/gemini-1.5-flash:generateContent"

    def generate_summary(self, transcript_text: str, custom_prompt: str = None) -> str:
        if not self.api_key:
            return "[Error] No Gemini API Key configured."
            
        default_prompt = """
        You are a medical assistant AI. Below is a transcribed and diarized conversation.
        Format the key medical information into structured SOAP notes. Use the following sections:
        Chief Complaint:
        HPI:
        ROS:
        PE:
        Medications:
        Past Medical History:
        Social History:
        Assessment:
        Plan:
        
        Conversation:
        """
        
        prompt = custom_prompt if custom_prompt else default_prompt
        
        headers = {"Content-Type": "application/json"}
        payload = {
            "contents": [{
                "parts": [{"text": f"{prompt}\n{transcript_text}"}]
            }]
        }
        
        try:
            response = requests.post(
                f"{self.url}?key={self.api_key}",
                headers=headers,
                json=payload
            )
            
            if response.status_code == 200:
                result = response.json().get("candidates", [{}])[0].get("content", {}).get("parts", [{}])[0].get("text", "[No result]")
                return result
            else:
                return f"[Error: {response.status_code}] {response.text}"
        except Exception as e:
            return f"[Exception] Failed to contact LLM: {str(e)}"

llm_service = LLMService()

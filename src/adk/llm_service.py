import os
import google.generativeai as genai
import ollama
import logging

class LLMService:
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self.use_local = os.getenv("USE_LOCAL_LLM", "False").lower() == "true"
        self.local_model = os.getenv("LOCAL_MODEL_NAME", "mistral")
        self.gemini_key = os.getenv("GEMINI_API_KEY")
        
        # Auto-switch if Gemini key is missing or invalid
        if not self.gemini_key or "PLACEHOLDER" in self.gemini_key:
            self.use_local = True
            self.logger.info("Gemini Key missing. Switching to Local LLM (Ollama).")

        if not self.use_local:
            genai.configure(api_key=self.gemini_key)

    def generate(self, prompt: str) -> str:
        if self.use_local:
            return self._generate_ollama(prompt)
        else:
            return self._generate_gemini(prompt)

    def _generate_gemini(self, prompt: str) -> str:
        try:
            model = genai.GenerativeModel("gemini-2.0-flash")
            response = model.generate_content(prompt)
            return response.text
        except Exception as e:
            self.logger.error(f"Gemini Error: {e}")
            return f"Error generating content (Gemini): {e}"

    def _generate_ollama(self, prompt: str) -> str:
        try:
            response = ollama.chat(model=self.local_model, messages=[
                {'role': 'user', 'content': prompt},
            ])
            return response['message']['content']
        except Exception as e:
            self.logger.error(f"Ollama Error: {e}")
            return f"Error generating content (Ollama): {e}. Please ensure Ollama is installed and running ('ollama serve')."

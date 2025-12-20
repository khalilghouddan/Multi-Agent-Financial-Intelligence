import os
import ollama
import logging
import time

class LLMService:
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self.local_model = os.getenv("LOCAL_MODEL_NAME", "qwen3-low")
        self.max_retries = 2
        self.timeout = 90  # Increased to 90 seconds
        
        self.logger.info(f"Using Local LLM: {self.local_model}")

    def generate(self, prompt: str) -> str:
        """Generate text using local Ollama model"""
        for attempt in range(self.max_retries):
            try:
                response = ollama.chat(
                    model=self.local_model, 
                    messages=[{'role': 'user', 'content': prompt}],
                    options={'timeout': self.timeout}
                )
                return response['message']['content']
            except Exception as e:
                self.logger.warning(f"Ollama attempt {attempt + 1}/{self.max_retries} failed: {e}")
                if attempt < self.max_retries - 1:
                    time.sleep(2 ** attempt)  # Exponential backoff
                else:
                    self.logger.error(f"Ollama Error after {self.max_retries} attempts: {e}")
                    return f"Error generating content (Ollama): {e}. Please ensure Ollama is installed and running ('ollama serve')."

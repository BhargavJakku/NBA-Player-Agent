import os 
from dotenv import load_dotenv 
from openai import OpenAI

load_dotenv()


class LLMClient:
    def __init__(self):
        self.provider = os.getenv("LLM_PROVIDER", "openai")
        self.model = os.getenv("LLM_MODEL", "gpt-4.1-mini")
        
        if self.provider == "openai":
            self.client = OpenAI(api_key = os.getenv("OPENAI_API_KEY"))
        else:
            raise ValueError(f"Unsupported provider: {self.provider}")

    def generate(self, prompt:str) -> str:
        try:
            if self.provider == "openai":
                response = self.client.responses.create(
                    model = self.model,
                    input = prompt,
                    temperature = 0.7
                    )
                return response.output_text
        except Exception as e:
            return f"Error generating response: {e}"

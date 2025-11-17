import requests
from typing import List
from .config import settings

class EmbeddingService:
    def __init__(self, api_key: str = None):
        self.api_key = api_key or settings.mistral_api_key
        self.base_url = "https://api.mistral.ai/v1/embeddings"
    
    def get_embedding(self, text: str) -> List[float]:
        """Получение эмбеддинга текста через Mistral API"""
        headers = {"Authorization": f"Bearer {self.api_key}"}
        data = {
            "model": settings.embedding_model,
            "input": text[:settings.max_input_length]
        }
        
        response = requests.post(self.base_url, json=data, headers=headers)
        response.raise_for_status()
        
        return response.json()["data"][0]["embedding"]

embedding_service = EmbeddingService()
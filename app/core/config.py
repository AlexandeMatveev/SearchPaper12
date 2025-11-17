import os
from dataclasses import dataclass
from dotenv import load_dotenv

load_dotenv()

@dataclass
class Settings:
    neo4j_uri: str = os.getenv("NEO4J_URI", "bolt://localhost:7687")
    neo4j_user: str = os.getenv("NEO4J_USER", "neo4j")
    neo4j_password: str = os.getenv("NEO4J_PASS", "password")
    mistral_api_key: str = os.getenv("MISTRAL_API_KEY")
    papers_dir: str = os.getenv("PAPERS_DIR", "./data/papers")
    
    # Embedding settings
    embedding_model: str = "mistral-embed"
    max_input_length: int = 4000

settings = Settings()
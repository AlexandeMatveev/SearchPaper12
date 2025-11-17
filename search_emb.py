import os
import requests
from pathlib import Path
from dotenv import load_dotenv
from neo4j import GraphDatabase

load_dotenv()

NEO4J_URI = os.getenv("NEO4J_URI")
NEO4J_USER = os.getenv("NEO4J_USER")
NEO4J_PASS = os.getenv("NEO4J_PASS")
MISTRAL_API_KEY = os.getenv("MISTRAL_API_KEY")
PAPERS_DIR = Path(os.getenv("PAPERS_DIR", "./data/papers"))

driver = GraphDatabase.driver(NEO4J_URI, auth=(NEO4J_USER, NEO4J_PASS))

def get_embedding(text: str):
    url = "https://api.mistral.ai/v1/embeddings"
    headers = {"Authorization": f"Bearer {MISTRAL_API_KEY}"}
    data = {"model": "mistral-embed", "input": text[:4000]}
    r = requests.post(url, json=data, headers=headers)
    r.raise_for_status()
    return r.json()["data"][0]["embedding"]

def process_papers():
    with driver.session() as session:
        papers = session.run("""
            MATCH (p:Paper)
            WHERE p.storage_uri IS NOT NULL
            RETURN p.paper_id AS pid, p.storage_uri AS uri
        """).data()

    for p in papers:
        file_path = Path(p["uri"].replace("file://", ""))
        if not file_path.exists():
            print(f"⚠️ Файл {file_path} не найден, пропускаю.")
            continue

        text = file_path.read_text(encoding="utf-8")
        emb = get_embedding(text)
        with driver.session() as session:
            session.run("""
                MATCH (p:Paper {paper_id: $pid})
                SET p.embedding = $emb
            """, pid=p["pid"], emb=emb)
        print(f"✅ {p['pid']} — embedding сохранён ({len(emb)} dim)")

if __name__ == "__main__":
    process_papers()
    driver.close()

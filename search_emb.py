import os
import sys
from pathlib import Path

# Добавляем app в путь для импортов
sys.path.append(os.path.join(os.path.dirname(__file__), 'app'))

from app.infrastructure.neo4j_repo import PaperRepository
from app.core.embeddings import embedding_service
from app.data.database import neo4j_connection

def process_papers():
    """Обработка статей и создание эмбеддингов"""
    repo = PaperRepository()
    papers = repo.get_all_papers()
    
    for paper in papers:
        if not paper.storage_uri:
            print(f"⚠️ У статьи {paper.paper_id} нет storage_uri, пропускаю.")
            continue
            
        file_path = Path(paper.storage_uri.replace("file://", ""))
        if not file_path.exists():
            print(f"⚠️ Файл {file_path} не найден, пропускаю.")
            continue

        try:
            text = file_path.read_text(encoding="utf-8")
            emb = embedding_service.get_embedding(text)
            repo.update_paper_embedding(paper.paper_id, emb)
            print(f"✅ {paper.paper_id} — embedding сохранён ({len(emb)} dim)")
        except Exception as e:
            print(f"❌ Ошибка при обработке {paper.paper_id}: {e}")

if __name__ == "__main__":
    process_papers()
    neo4j_connection.close()
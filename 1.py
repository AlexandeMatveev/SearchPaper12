import os
from pathlib import Path
from neo4j import GraphDatabase

# === Настройки ===
NEO4J_URI = "bolt://localhost:7687"
NEO4J_USER = "neo4j"
NEO4J_PASS = "123456789"

# Папка, где реально хранятся статьи
PAPERS_DIR = Path(r"C:/Users/0/Desktop/статья приложение/papers")
PAPERS_DIR.mkdir(parents=True, exist_ok=True)

# Старый префикс в базе, который нужно заменить
OLD_PREFIX = "file:///data/papers/"
NEW_PREFIX = f"file://{PAPERS_DIR}/"

# === Подключение к Neo4j ===
driver = GraphDatabase.driver(NEO4J_URI, auth=(NEO4J_USER, NEO4J_PASS))

with driver.session() as session:
    papers = session.run("""
        MATCH (p:Paper)
        RETURN p.paper_id AS paper_id, p.title AS title, p.storage_uri AS storage_uri
    """).data()

for p in papers:
    paper_id = p["paper_id"]
    title = p.get("title", "Без названия")
    storage_uri = p.get("storage_uri")

    # Исправляем путь в Neo4j, если старый
    if storage_uri and storage_uri.startswith(OLD_PREFIX):
        storage_uri = storage_uri.replace(OLD_PREFIX, NEW_PREFIX)
        with driver.session() as session:
            session.run("""
                MATCH (p:Paper {paper_id: $paper_id})
                SET p.storage_uri = $storage_uri
            """, paper_id=paper_id, storage_uri=storage_uri)
        print(f"🔧 Исправлен storage_uri для {paper_id}")

    # Проверяем наличие файла
    file_path = PAPERS_DIR / f"{paper_id}.txt"
    if not file_path.exists():
        with open(file_path, "w", encoding="utf-8") as f:
            f.write(f"{title}\n\n(добавьте сюда текст статьи)")
        print(f"📝 Создан файл {file_path.name}")
    else:
        print(f"✅ Уже есть: {file_path.name}")

driver.close()
print("✨ Готово! Все пути исправлены и отсутствующие файлы созданы.")

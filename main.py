import os
import requests
from fastapi import FastAPI
from dotenv import load_dotenv
from neo4j import GraphDatabase


from strawberry.fastapi import GraphQLRouter
import strawberry 


from schema import Query



schema = strawberry.Schema(Query)



load_dotenv()

NEO4J_URI = os.getenv("NEO4J_URI")
NEO4J_USER = os.getenv("NEO4J_USER")
NEO4J_PASS = os.getenv("NEO4J_PASS")
MISTRAL_API_KEY = os.getenv("MISTRAL_API_KEY")

driver = GraphDatabase.driver(NEO4J_URI, auth=(NEO4J_USER, NEO4J_PASS))
app = FastAPI(title="Semantic Paper Search")

def get_embedding(query: str):
    url = "https://api.mistral.ai/v1/embeddings"
    headers = {"Authorization": f"Bearer {MISTRAL_API_KEY}"}
    data = {"model": "mistral-embed", "input": query}
    r = requests.post(url, json=data, headers=headers)
    r.raise_for_status()
    return r.json()["data"][0]["embedding"]




# Подключаем GraphQL через роутер
graphql_app = GraphQLRouter(schema)

# Добавляем роут для /graphql
app.include_router(graphql_app, prefix="/graphql")


@app.get("/search")
def search_papers(q: str, top_k: int = 5):
    query_emb = get_embedding(q)
    with driver.session() as session:
        results = session.run("""
            CALL db.index.vector.queryNodes('paper_embeddings_index', $top_k, $emb)
            YIELD node, score
            RETURN node.title AS title, node.link AS link, node.year AS year, node.bibtex AS bibtex, score
            ORDER BY score DESC
        """, top_k=top_k, emb=query_emb).data()
    return results



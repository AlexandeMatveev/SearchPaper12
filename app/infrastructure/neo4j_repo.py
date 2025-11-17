from typing import List, Optional
from ..data.database import neo4j_connection
from ..domain.models import Paper, SearchResult
from ..core.embeddings import embedding_service

class PaperRepository:
    def __init__(self):
        self.connection = neo4j_connection
    
    def search_similar_papers(self, query: str, top_k: int = 5) -> List[SearchResult]:
        """Поиск семантически похожих статей"""
        query_embedding = embedding_service.get_embedding(query)
        
        results = self.connection.execute_query("""
            CALL db.index.vector.queryNodes('paper_embeddings_index', $top_k, $emb)
            YIELD node, score
            RETURN node.title AS title, node.link AS link, node.year AS year, 
                   node.bibtex AS bibtex, node.paper_id AS paper_id, score
            ORDER BY score DESC
        """, {"top_k": top_k, "emb": query_embedding})
        
        search_results = []
        for result in results:
            paper = Paper(
                paper_id=result["paper_id"],
                title=result["title"],
                link=result["link"],
                year=result["year"],
                bibtex=result["bibtex"]
            )
            search_results.append(SearchResult(paper=paper, similarity_score=result["score"]))
        
        return search_results
    
    def get_all_papers(self) -> List[Paper]:
        """Получение всех статей (для обработки эмбеддингов)"""
        results = self.connection.execute_query("""
            MATCH (p:Paper)
            WHERE p.storage_uri IS NOT NULL
            RETURN p.paper_id AS paper_id, p.storage_uri AS storage_uri,
                   p.title AS title, p.link AS link, p.year AS year, p.bibtex AS bibtex
        """)
        
        papers = []
        for result in results:
            paper = Paper(
                paper_id=result["paper_id"],
                title=result["title"],
                link=result["link"],
                year=result["year"],
                bibtex=result["bibtex"],
                storage_uri=result["storage_uri"]
            )
            papers.append(paper)
        
        return papers
    
    def update_paper_embedding(self, paper_id: str, embedding: List[float]) -> None:
        """Обновление эмбеддинга статьи"""
        self.connection.execute_query("""
            MATCH (p:Paper {paper_id: $paper_id})
            SET p.embedding = $embedding
        """, {"paper_id": paper_id, "embedding": embedding})
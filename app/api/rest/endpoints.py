from fastapi import APIRouter, HTTPException
from typing import List
from ...infrastructure.neo4j_repo import PaperRepository
from ...domain.models import SearchResult

router = APIRouter(prefix="/api/v1")
paper_repo = PaperRepository()

@router.get("/search", response_model=List[dict])
async def search_papers(q: str, top_k: int = 5):
    """REST endpoint для поиска статей"""
    try:
        results = paper_repo.search_similar_papers(q, top_k)
        return [
            {
                "paper": {
                    "paper_id": result.paper.paper_id,
                    "title": result.paper.title,
                    "link": result.paper.link,
                    "year": result.paper.year,
                    "bibtex": result.paper.bibtex
                },
                "similarity_score": result.similarity_score
            }
            for result in results
        ]
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/health")
async def health_check():
    """Health check endpoint"""
    return {"status": "healthy", "service": "Semantic Paper Search"}
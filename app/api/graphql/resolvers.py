from typing import List
from app.infrastructure.neo4j_repo import PaperRepository
from .types import PaperType, SearchResultType, SearchInput
from typing import List
from app.core.similarity import similarity_calculator
from .types import SimilarityResult, SimilarityInput
class PaperResolvers:
    def __init__(self):
        self.paper_repo = PaperRepository()
    
    async def search_papers(self, search_input: SearchInput) -> List[SearchResultType]:
        """Резолвер для поиска статей"""
        search_results = self.paper_repo.search_similar_papers(
            search_input.query, 
            search_input.top_k
        )
        
        return [
            SearchResultType(
                paper=PaperType(
                    paper_id=result.paper.paper_id,
                    title=result.paper.title,
                    link=result.paper.link,
                    year=result.paper.year,
                    bibtex=result.paper.bibtex
                ),
                similarity_score=result.similarity_score
            )
            for result in search_results
        ]

paper_resolvers = PaperResolvers()


class SimilarityResolvers:
    
    async def calculate_cosine_similarity(self, input_data: SimilarityInput) -> SimilarityResult:
        """GraphQL резолвер для вычисления косинусного сходства"""
        try:
            similarity_score = similarity_calculator.cosine_similarity(
                input_data.vector1, 
                input_data.vector2
            )
            
            return SimilarityResult(
                similarity_score=similarity_score,
                algorithm="cosine"
            )
            
        except Exception as e:
            # Логирование ошибки
            print(f"Error calculating cosine similarity: {e}")
            return SimilarityResult(
                similarity_score=0.0,
                algorithm="cosine"
            )

similarity_resolvers = SimilarityResolvers()
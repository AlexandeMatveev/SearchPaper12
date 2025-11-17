import strawberry
from typing import List
from .types import PaperType, SearchResultType, SearchInput
from .types import SimilarityResult, SimilarityInput
from .resolvers import paper_resolvers
from .resolvers import similarity_resolvers

@strawberry.type
class Query:
    @strawberry.field
    def search_papers(self, query: str, top_k: int = 5) -> List[SearchResultType]:
        """Поиск статей по семантическому сходству"""
        return paper_resolvers.search_papers(SearchInput(query=query, top_k=top_k))
    
    @strawberry.field
    def calculate_cosine_similarity(self, input: SimilarityInput) -> SimilarityResult:
        """Вычисление косинусного сходства между двумя векторами"""
        return similarity_resolvers.calculate_cosine_similarity(input)

schema = strawberry.Schema(Query)
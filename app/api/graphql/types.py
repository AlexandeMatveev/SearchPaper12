import strawberry
from typing import List

@strawberry.type
class PaperType:
    paper_id: str
    title: str
    link: str
    year: int
    bibtex: str

@strawberry.type
class SearchResultType:
    paper: PaperType
    similarity_score: float

@strawberry.input
class SearchInput:
    query: str
    top_k: int = 5



@strawberry.type
class SimilarityResult:
    similarity_score: float
    algorithm: str

@strawberry.input
class SimilarityInput:
    vector1: List[float]
    vector2: List[float]
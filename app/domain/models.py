from dataclasses import dataclass
from typing import List, Optional

@dataclass
class Paper:
    paper_id: str
    title: str
    link: str
    year: int
    bibtex: str
    embedding: Optional[List[float]] = None
    storage_uri: Optional[str] = None

@dataclass
class SearchResult:
    paper: Paper
    similarity_score: float
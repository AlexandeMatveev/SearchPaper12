import numpy as np
from typing import List

class SimilarityCalculator:
    @staticmethod
    def cosine_similarity(vec1: List[float], vec2: List[float]) -> float:
        """Вычисление косинусного сходства между двумя векторами"""
        if not vec1 or not vec2:
            return 0.0
            
        a = np.array(vec1)
        b = np.array(vec2)
        
        dot_product = np.dot(a, b)
        norm_a = np.linalg.norm(a)
        norm_b = np.linalg.norm(b)
        
        if norm_a == 0 or norm_b == 0:
            return 0.0
            
        return dot_product / (norm_a * norm_b)

similarity_calculator = SimilarityCalculator()
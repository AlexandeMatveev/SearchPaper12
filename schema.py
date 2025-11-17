import strawberry
from typing import List

# Используем ранее определённый тип
@strawberry.type
class TextType:
    content: str
    similarity: float



@strawberry.type
class Query:
    @strawberry.field
    def search_similar_texts(self, text: str) -> List[TextType]:
        # Получаем эмбеддинг запроса
        query_embedding = get_text_embedding(text)
        
        # Сравниваем с базой (пример — список кортежей (текст, эмбеддинг))
        results = []
        for stored_text, stored_embedding in DATABASE:
            sim = cosine_similarity(query_embedding, stored_embedding)
            if sim > 0.7:  # порог
                results.append(TextType(content=stored_text, similarity=float(sim)))
        
        # Сортируем по убыванию схожести
        results.sort(key=lambda x: x.similarity, reverse=True)
        return results[:5]  # топ-5

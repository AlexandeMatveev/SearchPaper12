import uvicorn
from fastapi import FastAPI
from strawberry.fastapi import GraphQLRouter

from app.api.graphql.schema import schema
from app.api.rest.endpoints import router as rest_router
from app.data.database import neo4j_connection
from app.core.config import settings

# Создание FastAPI приложения
app = FastAPI(
    title="Semantic Paper Search API",
    description="API для семантического поиска научных статей",
    version="1.0.0"
)

# Подключение GraphQL
graphql_app = GraphQLRouter(schema)
app.include_router(graphql_app, prefix="/graphql")

# Подключение REST API
app.include_router(rest_router)

@app.on_event("startup")
async def startup_event():
    """Действия при запуске приложения"""
    print("🚀 Semantic Paper Search API запущен")

@app.on_event("shutdown")
async def shutdown_event():
    """Действия при завершении работы"""
    neo4j_connection.close()
    print("👋 Приложение остановлено")

if __name__ == "__main__":
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8000,
        reload=True,
        log_level="info"
    )
from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.database import Base, engine
from app.routers.books import router as books_router


@asynccontextmanager
async def lifespan(_: FastAPI):
    async with engine.begin() as connection:
        await connection.run_sync(Base.metadata.create_all)
    yield
    await engine.dispose()


app = FastAPI(
    title="FastAPI Book API",
    description="FastAPI + SQLAlchemy 2.0 异步 CRUD 实践项目",
    version="1.0.0",
    lifespan=lifespan,
)
app.include_router(books_router)


@app.get("/health")
async def health() -> dict[str, str]:
    return {"status": "ok"}


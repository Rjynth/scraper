# api.py

from fastapi import FastAPI
from contextlib import asynccontextmanager
from scraper import fetch_tenders

# Функция для управления жизненным циклом приложения
@asynccontextmanager
async def lifespan(app: FastAPI):
    # До старта приложения — загружаем тендеры (100 штук)
    app.state.tenders = fetch_tenders(100)
    yield
    # Здесь можно добавить код для “teardown”, если нужно

app = FastAPI(lifespan=lifespan)

@app.get("/tenders")
def get_tenders():
    """
    Возвращает список тендеров, загруженных при старте приложения.
    """
    return app.state.tenders

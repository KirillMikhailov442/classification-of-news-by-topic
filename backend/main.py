
from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware

from routes.news import router as news_router

app = FastAPI(
    title="News Topic Classifier API",
    description="Классификация новостных статей BBC по темам",
    version="1.0.0",
)

@app.middleware("http")
async def no_cache(request: Request, call_next):
    response = await call_next(request)
    response.headers["Cache-Control"] = "no-store"
    return response

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173",
    ],
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(news_router)

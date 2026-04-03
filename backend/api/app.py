from contextlib import asynccontextmanager
import os

from dotenv import load_dotenv
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi_pagination import add_pagination
from prometheus_fastapi_instrumentator import Instrumentator
import redis.asyncio as redis
from fastapi_limiter import FastAPILimiter
from sqlmodel import Session

from api import database as db_module
from api.api_router import api_router
from api.config import Settings

env_path = "../.env"
load_dotenv(env_path)

REDIS_ENV = os.getenv("REDIS_DATABASE", "redis://redis:6379/")


def _create_lifespan(settings: Settings):
    @asynccontextmanager
    async def lifespan(app: FastAPI):
        db_module.create_db_and_tables()
        if settings.REDIS_ENABLED:
            redis_connection = redis.from_url(
                REDIS_ENV, encoding="utf-8", decode_responses=True
            )
            await FastAPILimiter.init(redis_connection)
        with Session(db_module.engine) as session:
            db_module.seed_sample_data(session)
        yield

    return lifespan


def create_app(settings: Settings):
    app = FastAPI(
        title=settings.PROJECT_NAME,
        version=settings.VERSION,
        docs_url="/docs",
        description=settings.DESCRIPTION,
        lifespan=_create_lifespan(settings),
    )

    app.add_middleware(
        CORSMiddleware,
        allow_origins=[
            "http://frontend:8080",
            "http://localhost:3000",
            "http://127.0.0.1:3000",
            "*",
        ],
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )
    app.include_router(api_router)
    Instrumentator().instrument(app).expose(app)
    add_pagination(app)
    return app

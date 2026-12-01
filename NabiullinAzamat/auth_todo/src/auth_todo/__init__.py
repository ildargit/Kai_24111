from contextlib import asynccontextmanager

from fastapi import FastAPI

from .database import Base, engine
from .models import Task, User
from .routers import auth, tasks


@asynccontextmanager
async def lifespan(app: FastAPI):
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    yield


app = FastAPI(title="Multi-user To-Do API", lifespan=lifespan)
app.include_router(auth.router)
app.include_router(tasks.router)

from typing import Annotated

from fastapi import Depends, FastAPI
from sqlalchemy import text
from sqlalchemy.ext.asyncio import AsyncSession

from app.db import get_db

app = FastAPI()


@app.get("/")
def get_root():
    return {"status": "ok"}


DBSession = Annotated[AsyncSession, Depends(get_db)]


@app.get("/ready")
async def db_health(db: DBSession):
    result = await db.execute(text("SELECT 1"))
    return {"db": "ok", "value": result.scalar()}

import secrets
import string
from fastapi import FastAPI, HTTPException, Depends
from fastapi.responses import RedirectResponse
from pydantic import BaseModel, HttpUrl
from sqlalchemy import create_engine, Column, String, Integer
from sqlalchemy.orm import declarative_base, sessionmaker, Session

DATABASE_URL = "sqlite:///./shortener.db"
engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(bind=engine, autoflush=False)
Base = declarative_base()


class Link(Base):
    __tablename__ = "links"
    key = Column(String, primary_key=True, index=True)
    url = Column(String, nullable=False)
    clicks = Column(Integer, default=0, nullable=False)


Base.metadata.create_all(bind=engine)
app = FastAPI(title="Shortener")
ALPHABET = string.ascii_letters + string.digits


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


class LinkIn(BaseModel):
    url: HttpUrl


class LinkOut(BaseModel):
    key: str
    short_url: str
    url: str


def gen_key(n=6):
    return "".join(secrets.choice(ALPHABET) for _ in range(n))


@app.post("/shorten", response_model=LinkOut)
def shorten(payload: LinkIn, db: Session = Depends(get_db)):
    url = str(payload.url)
    existing = db.query(Link).filter(Link.url == url).first()
    if existing:
        return {"key": existing.key, "short_url": f"/{existing.key}", "url": url}
    for _ in range(10):
        key = gen_key()
        if not db.query(Link).filter(Link.key == key).first():
            break
    else:
        raise HTTPException(500, "could not generate key")
    link = Link(key=key, url=url, clicks=0)
    db.add(link)
    db.commit()
    return {"key": key, "short_url": f"/{key}", "url": url}


@app.get("/{key}")
def redirect(key: str, db: Session = Depends(get_db)):
    link = db.query(Link).filter(Link.key == key).first()
    if not link:
        raise HTTPException(404, "not found")
    link.clicks += 1
    db.commit()
    return RedirectResponse(url=link.url, status_code=307)


@app.get("/stats/{key}")
def stats(key: str, db: Session = Depends(get_db)):
    link = db.query(Link).filter(Link.key == key).first()
    if not link:
        raise HTTPException(404, "not found")
    return {"key": link.key, "url": link.url, "clicks": link.clicks}
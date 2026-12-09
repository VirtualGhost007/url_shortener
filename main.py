from fastapi import FastAPI, HTTPException, Request, Depends
from fastapi.responses import RedirectResponse, Response
import secrets
from schemas import LinkStats, LinkCreate, LinkOut
from sqlalchemy import select
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
from database import Base, get_db, engine
from models import Link
app = FastAPI()
Base.metadata.create_all(bind=engine)

@app.get('/links', response_model=list[LinkStats])
def all_links(db: Session = Depends(get_db)):
    return db.scalars(select(Link)).all()

@app.get('/links/{short_code}', response_model=LinkStats)
def get_stats(short_code: str, db: Session = Depends(get_db)):
    saved = db.get(Link, short_code)
    if saved:
        return saved
    else:
        raise HTTPException(404, 'Code is invalid')

@app.get('/{short_code}')
def get_shortened(short_code: str, db: Session = Depends(get_db)):
    saved = db.get(Link, short_code)
    if saved:
        saved.count += 1
        db.commit()
        return RedirectResponse(saved.url, 302)
    else:
        raise HTTPException(404, 'Code is invalid')

@app.post('/links' ,response_model=LinkOut, status_code=201)
def create_link(link: LinkCreate, request: Request, response: Response, db: Session = Depends(get_db)):
    saved = db.scalar(select(Link).where(Link.url == str(link.url)))
    if saved:
        response.status_code = 200
        return {'short_url': str(request.base_url) + saved.short_code}
    else:
        while True:
            try:
                short_code = secrets.token_urlsafe(6)
                db.add(Link(short_code=short_code, url=str(link.url)))
                db.commit()
                return {'short_url': str(request.base_url) + short_code}

            except IntegrityError:
                db.rollback()
                saved = db.scalar(select(Link).where(Link.url == str(link.url)))
                if saved:
                    response.status_code = 200
                    return {'short_url': str(request.base_url) + saved.short_code}

@app.delete('/links/{short_code}', status_code=204)
def delete_link(short_code: str, db: Session = Depends(get_db)):
    saved = db.get(Link, short_code)
    if saved:
        db.delete(saved)
        db.commit()
    else:
        raise HTTPException(404, 'Code is invalid')



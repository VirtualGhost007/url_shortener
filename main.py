from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import RedirectResponse
from pydantic import BaseModel, HttpUrl
import secrets

app = FastAPI()
saved = {}

class LinkCreate(BaseModel):
    url: HttpUrl

class LinkOut(BaseModel):
    short_url: HttpUrl

class LinkStats(BaseModel):
    short_code: str
    url: HttpUrl
    count: int

@app.get('/links')
def all_links():
    return saved

@app.get('/links/{short_code}', response_model=LinkStats)
def get_stats(short_code: str):
    if short_code in saved:
        return saved[short_code]
    else:
        raise HTTPException(404, 'Code is invalid')

@app.get('/{short_code}')
def get_shortened(short_code: str):
    if short_code in saved:
        saved[short_code]['count'] += 1
        return RedirectResponse(saved[short_code]['url'], 302)
    else:
        raise HTTPException(404, 'Code is invalid')

@app.post('/links' ,response_model=LinkOut, status_code=201)
def create_link(link: LinkCreate, request: Request):
    short_code = secrets.token_urlsafe(6)
    while short_code in saved:
        short_code = secrets.token_urlsafe(6)
    saved[short_code] = {'short_code': short_code, **link.model_dump(mode='json'), 'count': 0}
    short_url = str(request.base_url) + short_code
    return {'short_url': short_url}




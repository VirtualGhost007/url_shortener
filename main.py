from fastapi import FastAPI, HTTPException
from fastapi.responses import RedirectResponse
from pydantic import BaseModel, HttpUrl

app = FastAPI()
saved = {}

class LinkCreate(BaseModel):
    url: HttpUrl

class LinkOut(BaseModel):
    short_code: str


@app.get('/{short_code}')
def get_shortened(short_code: str):
    if short_code in saved:
        saved[short_code]['count'] += 1
        return RedirectResponse(saved[short_code]['url'], 302)
    else:
        raise HTTPException(404, 'Code is invalid')

@app.post('/links' ,response_model=LinkOut, status_code=201)
def create_link(link: LinkCreate):
    saved['abcd'] = {'short_code': 'abcd', **link.model_dump(mode='json'), 'count': 0}
    return saved['abcd']

@app.get('/links/{short_code}')
def get_stats(short_code: str):
    if short_code in saved:
        return saved[short_code]
    else:
        raise HTTPException(404, 'Code is invalid')
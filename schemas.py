from pydantic import BaseModel, HttpUrl, ConfigDict

class LinkCreate(BaseModel):
    url: HttpUrl

class LinkOut(BaseModel):
    short_url: HttpUrl

class LinkStats(BaseModel):
    short_code: str
    url: HttpUrl
    count: int
    model_config = ConfigDict(from_attributes=True)
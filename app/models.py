from pydantic import BaseModel, HttpUrl
from typing import Optional

class URLBase(BaseModel):
    target_url: HttpUrl
    custom_key: Optional[str] = None

class URLCreate(URLBase):
    pass

class URLInfo(URLBase):
    short_key: str
    clicks: int = 0
    created_at: str

class URLResponse(BaseModel):
    short_url: str
    target_url: str
from fastapi import FastAPI, HTTPException, Depends
from fastapi.responses import RedirectResponse
from app.database import db
from app.models import URLCreate, URLResponse, URLInfo
from app.utils import validate_url, validate_custom_key, normalize_url
from app.config import settings
import datetime

app = FastAPI(title="URL Shortener", version="1.0.0")

#Создание короткой ссылки
@app.post("/shorten", response_model=URLResponse)
async def create_short_url(url_data: URLCreate):
    # Валидация URL
    if not validate_url(str(url_data.target_url)):
        raise HTTPException(status_code=400, detail="Invalid URL")
    
    # Валидация кастомного ключа
    if url_data.custom_key and not validate_custom_key(url_data.custom_key):
        raise HTTPException(
            status_code=400, 
            detail="Custom key must be 3-20 characters long and contain only letters, numbers and hyphens"
        )
    
    target_url = normalize_url(str(url_data.target_url))
    
    try:
        short_key = db.create_url(target_url, url_data.custom_key)
    except ValueError as e:
        raise HTTPException(status_code=409, detail=str(e))
    
    return URLResponse(
        short_url=f"{settings.base_url}/{short_key}",
        target_url=target_url
    )

#Перенаправление по короткой ссылке
@app.get("/{short_key}")
async def redirect_to_url(short_key: str):
    target_url = db.get_url(short_key)
    if not target_url:
        raise HTTPException(status_code=404, detail="URL not found")
    
    # Увеличиваем счетчик кликов
    db.increment_clicks(short_key)
    
    return RedirectResponse(url=target_url)

#Получение информации о короткой ссылке
@app.get("/info/{short_key}", response_model=URLInfo)
async def get_url_info(short_key: str):
    stats = db.get_stats(short_key)
    if not stats:
        raise HTTPException(status_code=404, detail="URL not found")
    
    return URLInfo(
        target_url=stats["target_url"],
        short_key=short_key,
        clicks=int(stats["clicks"]),
        created_at=stats["created_at"]
    )

#Проверка сервиса
@app.get("/health")
async def health_check():
    return {"status": "healthy", "timestamp": datetime.datetime.now().isoformat()}
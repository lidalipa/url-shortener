import redis
from datetime import datetime
from app.config import settings
from app.utils import generate_short_key

class RedisDB:
    def __init__(self):
        self.redis = redis.from_url(settings.redis_url, decode_responses=True)
    
    #Получение оригинального URL по короткому ключу
    def get_url(self, short_key: str) -> str:
        return self.redis.hget(f"url:{short_key}", "target_url")
    
    #Создание короткой ссылки
    def create_url(self, target_url: str, custom_key: str = None) -> str:
        if custom_key:
            if self.redis.exists(f"url:{custom_key}"):
                raise ValueError("Custom key already exists")
            short_key = custom_key
        else:
            short_key = generate_short_key(settings.url_length)
            # Гарантируем уникальность
            while self.redis.exists(f"url:{short_key}"):
                short_key = generate_short_key(settings.url_length)
        
        # Сохраняем в Redis как hash
        self.redis.hset(f"url:{short_key}", mapping={
            "target_url": target_url,
            "clicks": "0",
            "created_at": str(datetime.now())
        })
        
        return short_key
    
    #Увеличиваем счетчик кликов
    def increment_clicks(self, short_key: str):
        self.redis.hincrby(f"url:{short_key}", "clicks", 1)
    
    #Получение статистики по ссылке
    def get_stats(self, short_key: str) -> dict:
        return self.redis.hgetall(f"url:{short_key}")

# Глобальный экземпляр БД
db = RedisDB()
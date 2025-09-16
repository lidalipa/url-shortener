import re
import random
import string
from urllib.parse import urlparse
from fastapi import HTTPException

#Валидация URL
def validate_url(url: str) -> bool:
    try:
        result = urlparse(url)
        return all([result.scheme, result.netloc])
    except:
        return False

#Валидация кастомного ключа
def validate_custom_key(key: str) -> bool:
    if len(key) < 3 or len(key) > 20:
        return False
    # Разрешаем буквы, цифры и дефисы
    return bool(re.match(r'^[a-zA-Z0-9\-]+$', key))

#Генерация случайного короткого ключа
def generate_short_key(length: int = 6) -> str:
    chars = string.ascii_letters + string.digits
    return ''.join(random.choice(chars) for _ in range(length))

#Нормализация URL
def normalize_url(url: str) -> str:
    if not url.startswith(('http://', 'https://')):
        url = 'https://' + url
    return url
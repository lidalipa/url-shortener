import pytest
from fastapi.testclient import TestClient
from app.main import app
from app.database import RedisDB
import redis
from app import database

@pytest.fixture
def client():
    return TestClient(app)

@pytest.fixture
def test_db():
    # Используем тестовую БД
    test_redis = redis.Redis(host='redis', port=6379, db=1, decode_responses=True)
    test_redis.flushdb()
    
    original_db = database.db
    database.db = test_redis
    
    yield test_redis
    
    test_redis.flushdb()
    database.db = original_db
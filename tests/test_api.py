import uuid
def test_create_short_url(client, test_db):
    response = client.post("/shorten", json={
        "target_url": "https://google.com"
    })
    
    assert response.status_code == 200
    assert "short_url" in response.json()

def test_redirect_to_url(client, test_db):
    # Сначала создаем ссылку
    create_response = client.post("/shorten", json={
        "target_url": "https://google.com"
    })
    short_key = create_response.json()["short_url"].split("/")[-1]
    
    # Тестируем редирект
    response = client.get(f"/{short_key}", follow_redirects=False)
    assert response.status_code == 307

def test_custom_key(client, test_db):
    custom_key = f"test-key-{uuid.uuid4().hex[:8]}"
    
    response = client.post("/shorten", json={
        "target_url": "https://google.com",
        "custom_key": custom_key
    })
    
    assert response.status_code == 200
    assert response.json()["short_url"].endswith(custom_key)
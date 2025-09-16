from locust import HttpUser, task, between
import random
import string

class URLShortenerUser(HttpUser):
    wait_time = between(1, 3)

    def on_start(self):
        # curl -X POST -H "Content-Type: application/json" -d "{\"target_url\":\"https://httpbin.org/status/200\",\"custom_key\":\"httpbin200\"}" http://localhost:8000/shorten
        # curl -X POST -H "Content-Type: application/json" -d "{\"target_url\":\"https://httpbin.org/delay/1\",\"custom_key\":\"httpbindelay\"}" http://localhost:8000/shorten  
        # curl -X POST -H "Content-Type: application/json" -d "{\"target_url\":\"https://httpbin.org/json\",\"custom_key\":\"httpbinjson\"}" http://localhost:8000/shorten
        self.existing_keys = ["httpbin200", "httpbindelay", "httpbinjson"]

    @task(3)
    def test_redirect(self):
        if self.existing_keys:
            key = random.choice(self.existing_keys)
            self.client.get(f"/{key}")  

    @task(1)
    def test_create_url(self):
        self.client.post("/shorten", json={
            "target_url": f"https://example.com/{self.random_string()}"
        })

    def random_string(self, length=8):
        return ''.join(random.choices(string.ascii_lowercase + string.digits, k=length))
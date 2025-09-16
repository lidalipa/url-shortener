# 🔗 URL Shortener Service

🚀 Сервис сокращения URL на **FastAPI** с **Redis**, **Docker** и полным покрытием тестами

---

## ✨ Возможности

- **RESTful JSON API** — чистый и понятный интерфейс  
- **Кастомные короткие ссылки** — человекочитаемые алиасы  
- **Redis база данных** — высокопроизводительное хранение  
- **Docker контейнеры** — полная контейнеризация  
- **100% покрытие тестами** — полный набор тестов с `pytest`  
- **Нагрузочное тестирование** — производительность с `Locust`  
- **Swagger документация** — автоматическая OpenAPI документация  
- **Валидация и безопасность** — проверка URL и безопасная генерация ключей  

---

## 🏗️ Архитектура

- **Backend**: FastAPI (асинхронный фреймворк)  
- **База данных**: Redis (оптимизирована для частых запросов)  
- **Тестирование**: Pytest + Locust  
- **Контейнеризация**: Docker + Docker Compose  
- **Документация**: Swagger/OpenAPI  

---

## 📦 Быстрый старт

### С Docker (рекомендуется)
```bash
# Клонировать репозиторий
git clone https://github.com/ваш-username/url-shortener.git
cd url-shortener

# Запустить все сервисы
docker-compose up --build

# Приложение будет доступно по адресу
http://localhost:8000
```

### Без Docker
```bash
# Установить и запустить Redis
# Скачать с https://redis.io/download

# Создать виртуальное окружение
python -m venv venv
source venv/bin/activate  # Linux/Mac
venv\Scripts\activate     # Windows

# Установить зависимости
pip install -r requirements.txt

# Запустить приложение
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

---

## 🎯 Использование API

### Создание короткой ссылки
```bash
curl -X POST "http://localhost:8000/shorten" \
  -H "Content-Type: application/json" \
  -d '{"target_url": "https://example.com/very-long-url"}'
```

**Ответ:**
```json
{
  "short_url": "http://localhost:8000/abc123",
  "target_url": "https://example.com/very-long-url"
}
```

### С кастомным ключом
```bash
curl -X POST "http://localhost:8000/shorten"   -H "Content-Type: application/json"   -d '{
    "target_url": "https://example.com",
    "custom_key": "my-custom-link"
  }'
```

### Переход по короткой ссылке
Откройте в браузере:
```
http://localhost:8000/abc123
```

### Получение статистики
```bash
curl "http://localhost:8000/info/abc123"
```

---

## 📊 Документация API

Автоматическая документация доступна по адресу:

```
http://localhost:8000/docs
```

Swagger UI предоставляет:
- Полное описание всех endpoints  
- Интерактивное тестирование API  
- Примеры запросов и ответов  
- Схемы данных  

---

## 🧪 Тестирование

### Запуск тестов
```bash
# Все тесты
docker-compose run web pytest tests/ -v

# Только unit-тесты
docker-compose run web pytest tests/test_utils.py -v

# Только API тесты
docker-compose run web pytest tests/test_api.py -v
```

### Покрытие кода
```bash
# Генерация отчета о покрытии
docker-compose run web pytest tests/ --cov=app --cov-report=html

# Отчет будет доступен в htmlcov/index.html
```

### Нагрузочное тестирование
```bash
# Запуск Locust
docker-compose run load_test

# Web-интерфейс доступен по адресу
http://localhost:8090
```

---

## 📈 Производительность

Результаты нагрузочного тестирования:
- **37.55 RPS** — устойчивая нагрузка  
- **0% ошибок** — отказоустойчивость  
- **<50ms** — время ответа  
- **1663 запросов** — обработано без сбоев  

---

## 🗂️ Структура проекта
```
url-shortener/
├── app/                 # Основное приложение
│   ├── __init__.py
│   ├── main.py          # FastAPI приложение
│   ├── config.py        # Конфигурация
│   ├── database.py      # Работа с Redis
│   ├── models.py        # Pydantic модели
│   └── utils.py         # Вспомогательные функции
├── tests/               # Тесты
│   ├── __init__.py
│   ├── conftest.py      # Фикстуры pytest
│   ├── test_api.py      # API тесты
│   └── test_utils.py    # Unit-тесты
├── load_test/           # Нагрузочное тестирование
│   └── locustfile.py    # Сценарии Locust
├── Dockerfile           # Docker конфигурация
├── docker-compose.yml   # Docker Compose
├── requirements.txt     # Зависимости Python
├── .gitignore           # Git исключения
└── README.md            # Документация
```

---

## 🔧 Технологии

- Python 3.10  
- FastAPI 0.104  
- Redis 7.0  
- Pydantic 1.10  
- Pytest 7.4  
- Locust 2.20  
- Docker + Docker Compose  

---

## 📝 Лицензия
Проект распространяется под лицензией **MIT**. Подробнее см. в файле [LICENSE](LICENSE).  

---

## 📮 Контакты

Автор: Лидия Липатова 
Email:
lipatovala@bk.ru (Основной)
linalime030205@gmail.com  

🔗 [Project Link](https://github.com/lidalipa/url-shortener)

import pytest
from app.utils import validate_url, validate_custom_key, generate_short_key, normalize_url

class TestUtils:
    # Тесты для утилитных функций из utils.py
    
    def test_validate_url_valid(self):
        #Тест валидации корректных URL
        assert validate_url("https://google.com") == True
        assert validate_url("http://example.com") == True
        assert validate_url("https://sub.domain.com/path?query=param") == True
    
    def test_validate_url_invalid(self):
        #Тест валидации некорректных URL
        assert validate_url("not-a-url") == False
        assert validate_url("google.com") == False  # нет схемы
        assert validate_url("https://") == False    # нет домена
        assert validate_url("") == False            # пустая строка
    
    def test_validate_custom_key_valid(self):
        #Тест валидации корректных кастомных ключей
        assert validate_custom_key("abc") == True      # минимальная длина
        assert validate_custom_key("hello-world") == True  # с дефисом
        assert validate_custom_key("test123") == True  # буквы и цифры
        assert validate_custom_key("A-B-C") == True    # заглавные буквы
    
    def test_validate_custom_key_invalid(self):
        #Тест валидации некорректных кастомных ключей
        assert validate_custom_key("ab") == False      # слишком короткий
        assert validate_custom_key("very-long-key-name-that-exceeds") == False  # слишком длинный
        assert validate_custom_key("hello_world") == False  # нижнее подчеркивание
        assert validate_custom_key("test@mail") == False    # спецсимвол
        assert validate_custom_key("русский") == False      # кириллица
        assert validate_custom_key("") == False             # пустая строка
    
    def test_generate_short_key_length(self):
        #Тест генерации ключей правильной длины
        key = generate_short_key(6)
        assert len(key) == 6
        
        key = generate_short_key(8)
        assert len(key) == 8
    
    def test_generate_short_key_chars(self):
        #Тест что ключ содержит только разрешенные символы
        key = generate_short_key(10)
        # Должен содержать только буквы и цифры
        assert all(c.isalnum() for c in key)
    
    def test_generate_short_key_unique(self):
        #Тест что ключи генерируются разные
        key1 = generate_short_key(6)
        key2 = generate_short_key(6)
        # С большой вероятностью ключи будут разные
        assert key1 != key2
    
    def test_normalize_url_with_scheme(self):
        #Тест нормализации URL со схемой
        assert normalize_url("https://google.com") == "https://google.com"
        assert normalize_url("http://example.com") == "http://example.com"
    
    def test_normalize_url_without_scheme(self):
        #Тест нормализации URL без схемы
        assert normalize_url("google.com") == "https://google.com"
        assert normalize_url("example.com/path") == "https://example.com/path"
    
    def test_normalize_url_empty(self):
        #Тест нормализации пустого URL
        assert normalize_url("") == "https://"
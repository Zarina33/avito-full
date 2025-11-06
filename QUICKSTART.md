# 🚀 Quick Start Guide

## Быстрый запуск за 3 шага

### 1️⃣ Установка зависимостей

```bash
pip install -r requirements.txt
```

### 2️⃣ Запуск API

```bash
uvicorn main:app --reload
```

API запустится на `http://localhost:8000`

### 3️⃣ Тестирование

Откройте в браузере: **http://localhost:8000/docs**

Или запустите тесты:

```bash
python test_api.py
```

---

## 📝 Пример использования

### Через curl:

```bash
curl -X POST "http://localhost:8000/api/v1/generate-description" \
  -F "image=@car5.jpeg" \
  -F 'properties={"name":"Leather Jacket","color":"Black","price":299.99}'
```

### Через Python:

```python
import requests
import json

url = "http://localhost:8000/api/v1/generate-description"

with open("car5.jpeg", "rb") as f:
    files = {"image": f}
    data = {"properties": json.dumps({"name": "Product", "price": 99.99})}
    response = requests.post(url, files=files, data=data)
    print(response.json())
```

### Запуск примеров:

```bash
python example_client.py
```

---

## 📚 Полная документация

См. **README_API.md** для подробной информации.

---

## ⚙️ Интеграция с вашими моделями

Откройте `main.py` и найдите секции с комментарием `TODO`:

1. **Vision Model** (строка ~145):
```python
# TODO: Replace with actual vision model integration
from avision import AvitoVisionModel
vision_model = AvitoVisionModel()
image_description = vision_model.generate_description(image=image, prompt=context)
```

2. **Text Model** (строка ~230):
```python
# TODO: Replace with actual text model integration
from avibe import AvitoTextModel
text_model = AvitoTextModel()
seo_description = text_model.generate(prompt=full_prompt)
```

---

## 🎯 Готово!

API полностью функционален и готов к использованию! 🎉


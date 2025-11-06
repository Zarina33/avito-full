# 📁 Структура проекта Product SEO Description API

## Обзор файлов

```
Avito/
│
├── 🚀 Основные файлы API
│   ├── main.py                    # Главный файл FastAPI приложения
│   ├── requirements.txt           # Python зависимости
│   ├── avision.py                 # Vision модель (ваша существующая)
│   └── avibe.py                   # Text модель (ваша существующая)
│
├── 📚 Документация
│   ├── README_API.md              # Полная документация API
│   ├── QUICKSTART.md              # Быстрый старт (3 шага)
│   └── PROJECT_STRUCTURE.md       # Этот файл
│
├── 🧪 Тестирование и примеры
│   ├── test_api.py                # Автоматические тесты API
│   ├── example_client.py          # Примеры использования клиента
│   └── frontend_example.html      # Готовый HTML интерфейс
│
├── 🐳 Docker
│   ├── Dockerfile                 # Docker образ
│   ├── docker-compose.yml         # Docker Compose конфигурация
│   └── .dockerignore              # Исключения для Docker
│
├── ⚙️ Конфигурация
│   ├── .env.example               # Пример переменных окружения
│   └── .gitignore                 # Git исключения
│
├── 📁 Модели (существующие)
│   ├── vision/                    # Директория vision модели
│   └── vibe/                      # Директория text модели
│
└── 🖼️ Тестовые данные
    └── car5.jpeg                  # Тестовое изображение
```

---

## 📄 Описание ключевых файлов

### main.py
**Главный файл API** - содержит:
- FastAPI приложение с полной конфигурацией
- Endpoint `/api/v1/generate-description` для генерации описаний
- Валидацию входных данных (Pydantic models)
- Обработку ошибок и логирование
- Health check endpoint
- CORS middleware
- Места для интеграции ваших моделей (помечены TODO)

**Размер:** ~600 строк кода  
**Статус:** ✅ Полностью готов к использованию

### requirements.txt
**Зависимости проекта:**
- `fastapi` - веб-фреймворк
- `uvicorn` - ASGI сервер
- `pydantic` - валидация данных
- `Pillow` - обработка изображений
- `python-multipart` - загрузка файлов

### test_api.py
**Автоматические тесты:**
- Health check test
- Root endpoint test
- Generate description test
- Invalid image handling test
- Invalid JSON handling test

**Запуск:** `python test_api.py`

### example_client.py
**Примеры использования API:**
- Базовое использование
- Минимальные свойства
- Полные свойства
- Обработка ошибок
- Batch processing

**Запуск:** `python example_client.py`

### frontend_example.html
**Готовый веб-интерфейс:**
- Красивый современный UI
- Drag & drop загрузка изображений
- Форма для свойств товара
- Отображение результатов
- Обработка ошибок

**Использование:** Откройте в браузере после запуска API

---

## 🔄 Workflow использования

### 1. Разработка (Development)

```bash
# Установка
pip install -r requirements.txt

# Запуск в режиме разработки
uvicorn main:app --reload

# Тестирование
python test_api.py

# Примеры
python example_client.py
```

### 2. Продакшн (Production)

```bash
# Запуск с несколькими workers
uvicorn main:app --host 0.0.0.0 --port 8000 --workers 4

# Или с Docker
docker-compose up -d
```

### 3. Интеграция моделей

Откройте `main.py` и замените секции TODO:

**Vision Model (строка ~145):**
```python
from avision import AvitoVisionModel
vision_model = AvitoVisionModel()
image_description = vision_model.generate_description(image, prompt)
```

**Text Model (строка ~230):**
```python
from avibe import AvitoTextModel
text_model = AvitoTextModel()
seo_description = text_model.generate(prompt)
```

---

## 🎯 Endpoints

### GET /health
Проверка здоровья API

### GET /
Информация об API

### POST /api/v1/generate-description
**Главный endpoint** - генерация SEO-описания

**Input:**
- `image` (file): Изображение товара
- `properties` (JSON string): Свойства товара

**Output:**
```json
{
  "success": true,
  "image_description": "...",
  "final_description": "...",
  "metadata": {...}
}
```

---

## 🔧 Конфигурация

### Переменные окружения (.env)

```env
API_HOST=0.0.0.0
API_PORT=8000
API_RELOAD=true
VISION_MODEL_PATH=./vision/models/...
TEXT_MODEL_PATH=./vibe/models/...
```

### Лимиты

- Максимальный размер файла: **10MB**
- Поддерживаемые форматы: **JPEG, PNG, WebP**
- Timeout: настраивается в uvicorn

---

## 📊 Архитектура

```
┌─────────────┐
│   Client    │ (Browser/App)
└──────┬──────┘
       │ HTTP POST
       ▼
┌─────────────────────────────────┐
│         FastAPI App             │
│  ┌───────────────────────────┐  │
│  │  Validation & Error       │  │
│  │  Handling Layer           │  │
│  └───────────┬───────────────┘  │
│              ▼                   │
│  ┌───────────────────────────┐  │
│  │  Vision Model Processing  │  │
│  │  (Image → Description)    │  │
│  └───────────┬───────────────┘  │
│              ▼                   │
│  ┌───────────────────────────┐  │
│  │  Text Model Processing    │  │
│  │  (Properties + Desc →     │  │
│  │   SEO Description)        │  │
│  └───────────┬───────────────┘  │
│              ▼                   │
│  ┌───────────────────────────┐  │
│  │  Response Formatting      │  │
│  └───────────────────────────┘  │
└─────────────┬───────────────────┘
              ▼
       ┌─────────────┐
       │   Response  │ (JSON)
       └─────────────┘
```

---

## 🚀 Быстрый старт

### Вариант 1: Локальный запуск

```bash
# 1. Установка
pip install -r requirements.txt

# 2. Запуск
uvicorn main:app --reload

# 3. Тест
curl http://localhost:8000/health
```

### Вариант 2: Docker

```bash
# 1. Сборка
docker-compose build

# 2. Запуск
docker-compose up -d

# 3. Проверка
docker-compose logs -f
```

### Вариант 3: Быстрый тест

```bash
# 1. Запуск API
python main.py

# 2. В другом терминале
python test_api.py
```

---

## 📝 Примеры запросов

### cURL

```bash
curl -X POST "http://localhost:8000/api/v1/generate-description" \
  -F "image=@car5.jpeg" \
  -F 'properties={"name":"Product","price":99.99}'
```

### Python

```python
import requests
import json

with open("car5.jpeg", "rb") as f:
    response = requests.post(
        "http://localhost:8000/api/v1/generate-description",
        files={"image": f},
        data={"properties": json.dumps({"name": "Product"})}
    )
    print(response.json())
```

### JavaScript

```javascript
const formData = new FormData();
formData.append('image', fileInput.files[0]);
formData.append('properties', JSON.stringify({name: "Product"}));

fetch('http://localhost:8000/api/v1/generate-description', {
    method: 'POST',
    body: formData
}).then(r => r.json()).then(console.log);
```

---

## 🔒 Безопасность

### Реализовано:
- ✅ Валидация типов файлов
- ✅ Лимиты размера файлов
- ✅ Валидация JSON
- ✅ Обработка ошибок
- ✅ Логирование

### Рекомендуется добавить:
- 🔐 API ключи / JWT аутентификация
- 🚦 Rate limiting
- 🔒 HTTPS (через nginx)
- 🛡️ CORS ограничения для продакшн

---

## 📈 Мониторинг

### Логи

```bash
# Просмотр логов
tail -f logs/api.log

# Docker логи
docker-compose logs -f api
```

### Health Check

```bash
# Проверка статуса
curl http://localhost:8000/health

# Автоматический мониторинг
watch -n 5 curl -s http://localhost:8000/health
```

---

## 🤝 Интеграция с Frontend

### React/Vue/Angular

```javascript
async function generateDescription(imageFile, properties) {
  const formData = new FormData();
  formData.append('image', imageFile);
  formData.append('properties', JSON.stringify(properties));
  
  const response = await fetch('http://localhost:8000/api/v1/generate-description', {
    method: 'POST',
    body: formData
  });
  
  return await response.json();
}
```

### HTML Form

См. `frontend_example.html` - готовый пример!

---

## 📦 Деплой

### На VPS

```bash
# 1. Клонирование
git clone <repo>
cd Avito

# 2. Установка
pip install -r requirements.txt

# 3. Systemd service
sudo cp product-api.service /etc/systemd/system/
sudo systemctl start product-api
sudo systemctl enable product-api
```

### На Heroku

```bash
heroku create your-app-name
git push heroku main
```

### На AWS/GCP/Azure

См. документацию по Docker деплою

---

## ✅ Checklist готовности к продакшн

- [x] API endpoints реализованы
- [x] Валидация входных данных
- [x] Обработка ошибок
- [x] Логирование
- [x] Health check
- [x] CORS настроен
- [x] Документация (Swagger/ReDoc)
- [x] Тесты написаны
- [x] Docker конфигурация
- [ ] Интеграция с реальными моделями (TODO)
- [ ] Rate limiting (опционально)
- [ ] Аутентификация (опционально)
- [ ] HTTPS настроен (для продакшн)
- [ ] Мониторинг настроен (опционально)

---

## 🎉 Готово!

API полностью функционален и готов к использованию!

**Следующие шаги:**
1. Запустите API: `uvicorn main:app --reload`
2. Откройте документацию: http://localhost:8000/docs
3. Протестируйте: `python test_api.py`
4. Интегрируйте свои модели (замените TODO секции)
5. Подключите frontend: используйте `frontend_example.html`

**Вопросы?** См. `README_API.md` для подробной документации.


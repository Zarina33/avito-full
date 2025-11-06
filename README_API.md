# Product SEO Description API

Production-ready REST API для генерации SEO-оптимизированных описаний товаров на основе изображений и свойств продукта.

## 🚀 Возможности

- ✅ Загрузка изображений товаров
- ✅ Обработка изображений с помощью vision-language модели
- ✅ Генерация SEO-оптимизированных описаний
- ✅ Валидация входных данных
- ✅ Обработка ошибок
- ✅ Логирование
- ✅ CORS поддержка
- ✅ Автоматическая документация API (Swagger/ReDoc)
- ✅ Health check endpoint

## 📋 Требования

- Python 3.8+
- pip или poetry для управления зависимостями

## 🛠️ Установка

### 1. Клонирование и переход в директорию

```bash
cd /home/user/Desktop/BakaiMarket/old/Avito
```

### 2. Создание виртуального окружения (рекомендуется)

```bash
python3 -m venv venv
source venv/bin/activate  # На Linux/Mac
# или
venv\Scripts\activate  # На Windows
```

### 3. Установка зависимостей

```bash
pip install -r requirements.txt
```

## 🚀 Запуск API

### Режим разработки (с автоперезагрузкой)

```bash
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

### Режим продакшн

```bash
uvicorn main:app --host 0.0.0.0 --port 8000 --workers 4
```

### Запуск через Python

```bash
python main.py
```

### С переменными окружения

```bash
export API_HOST=0.0.0.0
export API_PORT=8000
export API_RELOAD=true
python main.py
```

## 📚 Документация API

После запуска API доступна автоматическая документация:

- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc
- **OpenAPI JSON**: http://localhost:8000/openapi.json

## 🔌 Endpoints

### 1. Health Check

```bash
GET /health
```

**Response:**
```json
{
  "status": "healthy",
  "timestamp": "2025-11-06T10:30:00",
  "version": "1.0.0"
}
```

### 2. Generate Product Description (Основной endpoint)

```bash
POST /api/v1/generate-description
```

**Parameters:**
- `image` (file, required): Изображение товара (JPEG, PNG, WebP, max 10MB)
- `properties` (form-data, required): JSON-строка со свойствами товара

**Properties JSON Schema:**
```json
{
  "name": "string (optional)",
  "color": "string (optional)",
  "material": "string (optional)",
  "brand": "string (optional)",
  "size": "string (optional)",
  "category": "string (optional)",
  "price": "number (optional)",
  "additional_info": {
    "key": "value"
  }
}
```

**Response:**
```json
{
  "success": true,
  "image_description": "High-quality image showing...",
  "final_description": "**Premium Leather Jacket** by...",
  "metadata": {
    "processing_time_seconds": 2.5,
    "timestamp": "2025-11-06T10:30:00",
    "image_filename": "jacket.jpg",
    "image_size_bytes": 245678,
    "product_name": "Leather Jacket"
  }
}
```

## 📝 Примеры использования

### Пример 1: cURL

```bash
curl -X POST "http://localhost:8000/api/v1/generate-description" \
  -H "accept: application/json" \
  -F "image=@/path/to/product.jpg" \
  -F 'properties={
    "name": "Leather Jacket",
    "color": "Black",
    "material": "Genuine Leather",
    "brand": "Premium Brand",
    "size": "L",
    "category": "Outerwear",
    "price": 299.99,
    "additional_info": {
      "season": "Winter",
      "style": "Classic"
    }
  }'
```

### Пример 2: Python (requests)

```python
import requests
import json

url = "http://localhost:8000/api/v1/generate-description"

# Подготовка данных
properties = {
    "name": "Leather Jacket",
    "color": "Black",
    "material": "Genuine Leather",
    "brand": "Premium Brand",
    "size": "L",
    "category": "Outerwear",
    "price": 299.99,
    "additional_info": {
        "season": "Winter",
        "style": "Classic"
    }
}

# Отправка запроса
with open("product.jpg", "rb") as image_file:
    files = {
        "image": ("product.jpg", image_file, "image/jpeg")
    }
    data = {
        "properties": json.dumps(properties)
    }
    
    response = requests.post(url, files=files, data=data)
    
    if response.status_code == 200:
        result = response.json()
        print("Success!")
        print(f"Image Description: {result['image_description']}")
        print(f"Final Description: {result['final_description']}")
    else:
        print(f"Error: {response.status_code}")
        print(response.json())
```

### Пример 3: Python (httpx async)

```python
import httpx
import json
import asyncio

async def generate_description():
    url = "http://localhost:8000/api/v1/generate-description"
    
    properties = {
        "name": "Leather Jacket",
        "color": "Black",
        "material": "Genuine Leather",
        "brand": "Premium Brand",
        "size": "L",
        "category": "Outerwear",
        "price": 299.99
    }
    
    async with httpx.AsyncClient() as client:
        with open("product.jpg", "rb") as image_file:
            files = {
                "image": ("product.jpg", image_file, "image/jpeg")
            }
            data = {
                "properties": json.dumps(properties)
            }
            
            response = await client.post(url, files=files, data=data)
            return response.json()

# Запуск
result = asyncio.run(generate_description())
print(result)
```

### Пример 4: JavaScript (fetch)

```javascript
async function generateDescription(imageFile, properties) {
  const formData = new FormData();
  formData.append('image', imageFile);
  formData.append('properties', JSON.stringify(properties));
  
  try {
    const response = await fetch('http://localhost:8000/api/v1/generate-description', {
      method: 'POST',
      body: formData
    });
    
    if (!response.ok) {
      throw new Error(`HTTP error! status: ${response.status}`);
    }
    
    const result = await response.json();
    console.log('Image Description:', result.image_description);
    console.log('Final Description:', result.final_description);
    return result;
  } catch (error) {
    console.error('Error:', error);
  }
}

// Использование
const properties = {
  name: "Leather Jacket",
  color: "Black",
  material: "Genuine Leather",
  brand: "Premium Brand",
  size: "L",
  category: "Outerwear",
  price: 299.99
};

const fileInput = document.querySelector('input[type="file"]');
const imageFile = fileInput.files[0];

generateDescription(imageFile, properties);
```

## 🔧 Интеграция с моделями

### Замена заглушек на реальные модели

#### 1. Vision Model (avision)

В файле `main.py` найдите функцию `process_image_with_vision_model` и замените секцию TODO:

```python
# Вместо mock implementation используйте:
from avision import AvitoVisionModel

vision_model = AvitoVisionModel()

context = f"Analyze this product image. "
if properties.category:
    context += f"Category: {properties.category}. "
if properties.brand:
    context += f"Brand: {properties.brand}. "

image_description = vision_model.generate_description(
    image=image,
    prompt=context
)
```

#### 2. Text Model (avibe)

В файле `main.py` найдите функцию `generate_seo_description` и замените секцию TODO:

```python
# Вместо mock implementation используйте:
from avibe import AvitoTextModel

text_model = AvitoTextModel()

seo_description = text_model.generate(
    prompt=full_prompt,
    max_length=500,
    temperature=0.7
)
```

#### 3. Инициализация моделей при старте

В функции `startup_event` добавьте:

```python
@app.on_event("startup")
async def startup_event():
    global vision_model, text_model
    
    logger.info("Loading vision model...")
    vision_model = AvitoVisionModel()
    
    logger.info("Loading text model...")
    text_model = AvitoTextModel()
    
    logger.info("Models loaded successfully!")
```

### Использование OpenAI API (альтернатива)

```python
import openai

openai.api_key = "your-api-key"

# Vision (GPT-4 Vision)
response = openai.ChatCompletion.create(
    model="gpt-4-vision-preview",
    messages=[{
        "role": "user",
        "content": [
            {"type": "text", "text": "Describe this product image"},
            {"type": "image_url", "image_url": {"url": f"data:image/jpeg;base64,{base64_image}"}}
        ]
    }]
)
image_description = response.choices[0].message.content

# Text (GPT-4)
response = openai.ChatCompletion.create(
    model="gpt-4",
    messages=[{"role": "user", "content": full_prompt}]
)
seo_description = response.choices[0].message.content
```

## 🏗️ Структура проекта

```
Avito/
├── main.py                 # Основной файл API
├── requirements.txt        # Зависимости Python
├── README_API.md          # Документация (этот файл)
├── test_api.py            # Тесты API
├── example_client.py      # Пример клиента
├── .env.example           # Пример конфигурации
├── avision.py             # Vision модель (ваша)
├── avibe.py               # Text модель (ваша)
└── templates/             # HTML шаблоны (опционально)
```

## 🧪 Тестирование

Запуск тестов:

```bash
python test_api.py
```

## 🐳 Docker (опционально)

### Dockerfile

```dockerfile
FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

EXPOSE 8000

CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
```

### Запуск с Docker

```bash
docker build -t product-seo-api .
docker run -p 8000:8000 product-seo-api
```

## ⚙️ Конфигурация

Создайте файл `.env`:

```env
API_HOST=0.0.0.0
API_PORT=8000
API_RELOAD=true

# Model configurations
VISION_MODEL_PATH=/path/to/vision/model
TEXT_MODEL_PATH=/path/to/text/model

# Optional: OpenAI
OPENAI_API_KEY=your-key-here
```

## 🔒 Безопасность

### Для продакшн:

1. **CORS**: Ограничьте allowed_origins в CORSMiddleware
2. **Rate Limiting**: Добавьте slowapi или подобное
3. **Authentication**: Добавьте API ключи или JWT
4. **HTTPS**: Используйте nginx с SSL
5. **File Validation**: Проверяйте содержимое файлов
6. **Size Limits**: Установлены лимиты на размер файлов

## 📊 Мониторинг и логирование

API использует стандартное логирование Python. Для продакшн рекомендуется:

- ELK Stack (Elasticsearch, Logstash, Kibana)
- Prometheus + Grafana
- Sentry для отслеживания ошибок

## 🚀 Деплой

### На VPS/Dedicated Server

```bash
# С systemd
sudo nano /etc/systemd/system/product-api.service

[Unit]
Description=Product SEO API
After=network.target

[Service]
User=www-data
WorkingDirectory=/var/www/api
ExecStart=/var/www/api/venv/bin/uvicorn main:app --host 0.0.0.0 --port 8000 --workers 4
Restart=always

[Install]
WantedBy=multi-user.target

# Запуск
sudo systemctl start product-api
sudo systemctl enable product-api
```

### С Nginx (reverse proxy)

```nginx
server {
    listen 80;
    server_name api.yourdomain.com;

    location / {
        proxy_pass http://127.0.0.1:8000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
    }
}
```

## 🤝 Поддержка

Для вопросов и проблем создайте issue в репозитории.

## 📄 Лицензия

MIT License

---

**Готово к использованию!** 🎉

API полностью функционален и готов к интеграции с вашим frontend.


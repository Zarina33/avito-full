# 🚀 Полное руководство по установке и запуску

## Содержание
1. [Системные требования](#системные-требования)
2. [Установка](#установка)
3. [Запуск](#запуск)
4. [Проверка работоспособности](#проверка-работоспособности)
5. [Интеграция моделей](#интеграция-моделей)
6. [Решение проблем](#решение-проблем)

---

## Системные требования

### Минимальные требования:
- **Python:** 3.8 или выше
- **RAM:** 2GB (4GB+ рекомендуется для моделей)
- **Диск:** 500MB свободного места
- **ОС:** Linux, macOS, Windows

### Проверка Python:
```bash
python --version
# или
python3 --version
```

Должно быть Python 3.8+

---

## Установка

### Шаг 1: Переход в директорию проекта

```bash
cd /home/user/Desktop/BakaiMarket/old/Avito
```

### Шаг 2: Создание виртуального окружения (рекомендуется)

**Linux/macOS:**
```bash
python3 -m venv venv
source venv/bin/activate
```

**Windows:**
```cmd
python -m venv venv
venv\Scripts\activate
```

После активации вы увидите `(venv)` в начале строки терминала.

### Шаг 3: Установка зависимостей

```bash
pip install --upgrade pip
pip install -r requirements.txt
```

**Ожидаемый вывод:**
```
Successfully installed fastapi-0.104.1 uvicorn-0.24.0 ...
```

### Шаг 4: Проверка установки

```bash
python -c "import fastapi; import uvicorn; print('✅ Все зависимости установлены!')"
```

---

## Запуск

### Вариант 1: Быстрый запуск (разработка)

```bash
uvicorn main:app --reload
```

**Вывод:**
```
INFO:     Uvicorn running on http://127.0.0.1:8000 (Press CTRL+C to quit)
INFO:     Started reloader process
INFO:     Started server process
INFO:     Waiting for application startup.
INFO:     Application startup complete.
```

### Вариант 2: Запуск через Python

```bash
python main.py
```

### Вариант 3: Продакшн режим

```bash
uvicorn main:app --host 0.0.0.0 --port 8000 --workers 4
```

### Вариант 4: Docker

```bash
# Сборка
docker-compose build

# Запуск
docker-compose up -d

# Проверка логов
docker-compose logs -f
```

---

## Проверка работоспособности

### 1. Проверка через браузер

Откройте в браузере:
- **Документация API:** http://localhost:8000/docs
- **Health Check:** http://localhost:8000/health
- **Альтернативная документация:** http://localhost:8000/redoc

### 2. Проверка через curl

```bash
# Health check
curl http://localhost:8000/health

# Ожидаемый ответ:
# {"status":"healthy","timestamp":"2025-11-06T...","version":"1.0.0"}
```

### 3. Автоматические тесты

```bash
python test_api.py
```

**Ожидаемый результат:**
```
🧪 PRODUCT SEO DESCRIPTION API - TEST SUITE
============================================================
✅ PASS - Health Check
✅ PASS - Root Endpoint
✅ PASS - Generate Description
✅ PASS - Invalid Image Handling
✅ PASS - Invalid JSON Handling
------------------------------------------------------------
Total: 5/5 tests passed (100.0%)
🎉 All tests passed!
```

### 4. Тестовый запрос

```bash
curl -X POST "http://localhost:8000/api/v1/generate-description" \
  -F "image=@car5.jpeg" \
  -F 'properties={"name":"Test Product","price":99.99}'
```

---

## Интеграция моделей

### Текущее состояние
API работает с **mock (заглушками)** моделей. Для использования реальных моделей:

### Шаг 1: Откройте main.py

```bash
nano main.py
# или
code main.py
# или любой другой редактор
```

### Шаг 2: Найдите секцию Vision Model (строка ~145)

Замените:
```python
# TODO: Replace with actual vision model integration
```

На:
```python
from avision import AvitoVisionModel

# Инициализация модели
vision_model = AvitoVisionModel()

# Генерация описания
image_description = vision_model.generate_description(
    image=image,
    prompt=context
)
```

### Шаг 3: Найдите секцию Text Model (строка ~230)

Замените:
```python
# TODO: Replace with actual text model integration
```

На:
```python
from avibe import AvitoTextModel

# Инициализация модели
text_model = AvitoTextModel()

# Генерация SEO описания
seo_description = text_model.generate(
    prompt=full_prompt,
    max_length=500,
    temperature=0.7
)
```

### Шаг 4: Инициализация при старте (опционально)

В функции `startup_event` (строка ~530):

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

### Шаг 5: Перезапустите API

```bash
# Остановите текущий процесс (Ctrl+C)
# Запустите снова
uvicorn main:app --reload
```

---

## Использование API

### Через Swagger UI (рекомендуется для начала)

1. Откройте http://localhost:8000/docs
2. Найдите endpoint `POST /api/v1/generate-description`
3. Нажмите "Try it out"
4. Загрузите изображение
5. Введите JSON с свойствами:
```json
{
  "name": "Кожаная куртка",
  "color": "Черный",
  "price": 299.99
}
```
6. Нажмите "Execute"

### Через Python клиент

```bash
python example_client.py
```

### Через HTML интерфейс

1. Убедитесь, что API запущен
2. Откройте `frontend_example.html` в браузере
3. Загрузите изображение
4. Заполните форму
5. Нажмите "Сгенерировать SEO-описание"

---

## Решение проблем

### Проблема: "ModuleNotFoundError: No module named 'fastapi'"

**Решение:**
```bash
# Убедитесь, что виртуальное окружение активировано
source venv/bin/activate  # Linux/Mac
venv\Scripts\activate     # Windows

# Переустановите зависимости
pip install -r requirements.txt
```

### Проблема: "Address already in use"

**Решение:**
```bash
# Найдите процесс на порту 8000
lsof -i :8000  # Linux/Mac
netstat -ano | findstr :8000  # Windows

# Остановите процесс или используйте другой порт
uvicorn main:app --reload --port 8001
```

### Проблема: API запускается, но не отвечает

**Решение:**
```bash
# Проверьте логи
tail -f logs/api.log

# Проверьте firewall
sudo ufw status  # Linux
```

### Проблема: "Cannot connect to API"

**Решение:**
```bash
# Убедитесь, что API запущен
curl http://localhost:8000/health

# Проверьте, что используете правильный адрес
# Если API на другом сервере:
curl http://YOUR_SERVER_IP:8000/health
```

### Проблема: Тесты не проходят

**Решение:**
```bash
# Убедитесь, что API запущен
uvicorn main:app --reload

# В другом терминале запустите тесты
python test_api.py

# Если нет тестового изображения
# Тесты автоматически создадут его
```

### Проблема: "Invalid image format"

**Решение:**
- Убедитесь, что загружаете изображение (JPEG, PNG, WebP)
- Проверьте размер файла (макс. 10MB)
- Попробуйте другое изображение

### Проблема: Медленная работа

**Решение:**
```bash
# Увеличьте количество workers
uvicorn main:app --workers 4

# Или используйте Docker с оптимизацией
docker-compose up -d
```

---

## Дополнительные настройки

### Изменение порта

```bash
uvicorn main:app --reload --port 8080
```

Или через переменные окружения:
```bash
export API_PORT=8080
python main.py
```

### Включение HTTPS (для продакшн)

Используйте nginx как reverse proxy:

```nginx
server {
    listen 443 ssl;
    server_name yourdomain.com;
    
    ssl_certificate /path/to/cert.pem;
    ssl_certificate_key /path/to/key.pem;
    
    location / {
        proxy_pass http://127.0.0.1:8000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }
}
```

### Настройка логирования

Создайте `.env` файл:
```env
LOG_LEVEL=DEBUG
```

---

## Следующие шаги

1. ✅ API установлен и запущен
2. ✅ Тесты пройдены
3. 🔄 Интегрируйте свои модели (замените TODO)
4. 🎨 Настройте frontend (используйте frontend_example.html)
5. 🚀 Деплой на сервер (см. README_API.md)

---

## Полезные команды

```bash
# Запуск API
uvicorn main:app --reload

# Тестирование
python test_api.py

# Примеры использования
python example_client.py

# Проверка здоровья
curl http://localhost:8000/health

# Просмотр документации
open http://localhost:8000/docs

# Остановка API
# Нажмите Ctrl+C в терминале где запущен API

# Деактивация виртуального окружения
deactivate
```

---

## Поддержка

- **Документация API:** http://localhost:8000/docs
- **Полная документация:** См. README_API.md
- **Структура проекта:** См. PROJECT_STRUCTURE.md
- **Быстрый старт:** См. QUICKSTART.md

---

## ✅ Checklist установки

- [ ] Python 3.8+ установлен
- [ ] Виртуальное окружение создано
- [ ] Зависимости установлены
- [ ] API запускается без ошибок
- [ ] Health check возвращает 200
- [ ] Документация открывается в браузере
- [ ] Тесты проходят успешно
- [ ] Тестовый запрос работает

Если все пункты отмечены - **поздравляем, установка завершена!** 🎉

---

## Контакты и помощь

Если возникли проблемы:
1. Проверьте раздел "Решение проблем" выше
2. Просмотрите логи API
3. Убедитесь, что все зависимости установлены
4. Проверьте версию Python

**API готов к использованию!** 🚀


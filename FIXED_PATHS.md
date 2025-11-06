# ✅ Пути к моделям исправлены!

## 📁 Локальные пути

Модели находятся в директории проекта:

```
/home/user/Desktop/BakaiMarket/old/Avito/
├── vibe/
│   ├── models/
│   └── tokenizers/
└── vision/
    └── models/
        └── models--AvitoTech--avision/
            └── snapshots/
                └── def8375a2aa67643348ffd93143691410576663f/
```

## ⚙️ Обновленные настройки в main.py

```python
# Пути к локальным моделям (в директории проекта)
VIBE_MODEL_DIR = "./vibe/models"
VIBE_TOKENIZER_DIR = "./vibe/tokenizers"
VISION_SNAPSHOT_DIR = "./vision/models/models--AvitoTech--avision/snapshots/def8375a2aa67643348ffd93143691410576663f"

# GPU настройка (вы изменили на GPU 0)
os.environ["CUDA_VISIBLE_DEVICES"] = "0"
```

## 🚀 Запуск

### Вариант 1: Через скрипт
```bash
./RUN_API.sh
```

### Вариант 2: Напрямую
```bash
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

### Вариант 3: Python
```bash
python main.py
```

## ✅ Зависимости установлены

- ✅ fastapi
- ✅ uvicorn
- ✅ python-multipart
- ✅ pydantic
- ✅ pillow
- ✅ torch (уже установлен)
- ✅ transformers (уже установлен)

## 🎯 Следующий шаг

Запустите API:

```bash
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

Затем откройте в браузере:
- **Swagger UI:** http://localhost:8000/docs
- **Health Check:** http://localhost:8000/health

## 📝 Примечание

Вы изменили GPU с 1 на 0:
```python
os.environ["CUDA_VISIBLE_DEVICES"] = "0"  # Было "1"
```

Если у вас несколько GPU и нужно использовать конкретный, убедитесь что выбран правильный.

---

**Готово к запуску!** 🚀


# 📦 Модели не включены в репозиторий

## ⚠️ Важно!

Папки `vibe/` и `vision/` с моделями **НЕ загружены в Git** из-за большого размера.

---

## 📥 Как получить модели

### Вариант 1: Скачать с Hugging Face

```bash
# Установите huggingface-cli
pip install huggingface-hub

# Скачайте Avibe (текстовая модель)
huggingface-cli download AvitoTech/avibe --local-dir ./vibe/models --local-dir-use-symlinks False

# Скачайте токенизатор Avibe
huggingface-cli download AvitoTech/avibe --local-dir ./vibe/tokenizers --local-dir-use-symlinks False

# Скачайте Avision (vision модель)
huggingface-cli download AvitoTech/avision --local-dir ./vision/models --local-dir-use-symlinks False
```

### Вариант 2: Использовать Python

```python
from transformers import AutoTokenizer, AutoModelForCausalLM, AutoProcessor, AutoModelForImageTextToText

# Avibe
tokenizer = AutoTokenizer.from_pretrained("AvitoTech/avibe", cache_dir="./vibe/tokenizers")
model = AutoModelForCausalLM.from_pretrained("AvitoTech/avibe", cache_dir="./vibe/models")

# Avision
processor = AutoProcessor.from_pretrained("AvitoTech/avision")
model = AutoModelForImageTextToText.from_pretrained("AvitoTech/avision", cache_dir="./vision/models")
```

### Вариант 3: Скопировать из существующей установки

Если у вас уже есть модели в другой директории:

```bash
# Скопируйте из вашей текущей установки
cp -r /path/to/your/vibe ./
cp -r /path/to/your/vision ./
```

---

## 📁 Требуемая структура

После загрузки моделей структура должна быть:

```
Avito/
├── vibe/
│   ├── models/
│   │   └── models--AvitoTech--avibe/
│   │       └── snapshots/
│   │           └── [snapshot_id]/
│   │               ├── config.json
│   │               ├── model-*.safetensors
│   │               └── ...
│   └── tokenizers/
│       └── models--AvitoTech--avibe/
│           └── snapshots/
│               └── [snapshot_id]/
│                   ├── tokenizer.json
│                   ├── vocab.json
│                   └── ...
│
└── vision/
    └── models/
        └── models--AvitoTech--avision/
            └── snapshots/
                └── def8375a2aa67643348ffd93143691410576663f/
                    ├── config.json
                    ├── model-*.safetensors
                    ├── preprocessor_config.json
                    └── ...
```

---

## 💾 Размер моделей

- **Avibe**: ~8-10 GB
- **Avision**: ~10-12 GB
- **Общий размер**: ~20 GB

Поэтому они не включены в Git репозиторий.

---

## ✅ Проверка

После загрузки моделей проверьте:

```bash
# Проверьте наличие папок
ls -la vibe/
ls -la vision/

# Запустите API
uvicorn main:app --reload
```

Если модели загружены правильно, вы увидите:

```
📥 Loading Avibe (text model)...
✅ Avibe loaded in X.XXs
📥 Loading Avision (vision model)...
✅ Avision loaded in X.XXs
🎉 All models loaded! Server ready
```

---

## 🔗 Ссылки на модели

- **Avibe**: https://huggingface.co/AvitoTech/avibe
- **Avision**: https://huggingface.co/AvitoTech/avision

---

## 📝 Примечание

Если вы клонировали этот репозиторий, **сначала загрузите модели** перед запуском API!


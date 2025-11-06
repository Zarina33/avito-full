# 🚀 Быстрая загрузка на GitHub

## ⚡ Самый быстрый способ

### 1. Добавьте все файлы (модели автоматически исключены)

```bash
git add .
```

### 2. Создайте коммит

```bash
git commit -m "Add Product SEO Description API with Avibe and Avision"
```

### 3. Отправьте на GitHub

```bash
git push
```

**Готово!** 🎉

---

## 📋 Или используйте скрипт

```bash
./PUSH_TO_GITHUB.sh
```

Скрипт автоматически:
- ✅ Проверит что модели исключены
- ✅ Добавит все файлы
- ✅ Создаст коммит
- ✅ Отправит на GitHub

---

## 🔍 Что будет загружено

✅ **Будет загружено:**
- `main.py` - FastAPI приложение
- `requirements.txt` - зависимости
- Все тесты и примеры
- Вся документация (*.md)
- Скрипты (*.sh)
- `app.py`, `avibe.py`, `avision.py`
- `templates/`, `car5.jpeg`

❌ **НЕ будет загружено:**
- `vibe/` - модели (~10 GB) ✅ исключены
- `vision/` - модели (~12 GB) ✅ исключены
- `__pycache__/`, `.venv/`, `*.log`

---

## 🆕 Если это первая загрузка

### 1. Создайте репозиторий на GitHub

Откройте: https://github.com/new

- Название: `product-seo-api` (или любое другое)
- Public или Private
- **НЕ** добавляйте README, .gitignore (они уже есть)

### 2. Подключите remote

Замените `YOUR_USERNAME` и `YOUR_REPO`:

```bash
git remote add origin https://github.com/YOUR_USERNAME/YOUR_REPO.git
```

### 3. Отправьте код

```bash
git push -u origin main
```

---

## 🔑 Если попросит авторизацию

**Username**: ваш GitHub username  
**Password**: Personal Access Token (НЕ пароль!)

### Создать токен:
1. https://github.com/settings/tokens
2. "Generate new token (classic)"
3. Выберите `repo` права
4. Скопируйте токен
5. Используйте вместо пароля

---

## ✅ Проверка

После push откройте ваш репозиторий на GitHub.

Вы должны увидеть:
- ✅ Все файлы проекта
- ✅ `MODELS_README.md` с инструкциями
- ❌ НЕТ папок `vibe/` и `vision/`

---

## 📝 Полный пример команд

```bash
# 1. Добавить файлы
git add .

# 2. Проверить что добавлено (vibe/ и vision/ НЕ должны быть)
git status

# 3. Коммит
git commit -m "Add Product SEO Description API"

# 4. Если первый раз - добавить remote
git remote add origin https://github.com/YOUR_USERNAME/YOUR_REPO.git

# 5. Отправить
git push -u origin main

# Или если уже настроено:
git push
```

---

## 🔄 Последующие обновления

```bash
git add .
git commit -m "Update: описание изменений"
git push
```

---

## 📦 Размер репозитория

- **Без моделей**: ~50-100 MB ✅
- **С моделями**: ~22 GB ❌ (слишком большой!)

Поэтому модели в `.gitignore`!

---

## 🆘 Проблемы?

См. подробную инструкцию: **GIT_COMMANDS.md**

---

**Готово!** Теперь ваш проект на GitHub! 🎉


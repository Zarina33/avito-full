# 🚀 Загрузка проекта на GitHub

## 📋 Пошаговая инструкция

### Шаг 1: Проверьте Git статус

```bash
cd /home/user/Desktop/BakaiMarket/old/Avito
git status
```

### Шаг 2: Добавьте все файлы (кроме моделей - они в .gitignore)

```bash
# Добавить все файлы
git add .

# Проверить что будет добавлено (модели НЕ должны быть в списке)
git status
```

**Важно:** Папки `vibe/` и `vision/` НЕ будут добавлены (они в .gitignore)

### Шаг 3: Создайте коммит

```bash
git commit -m "Add Product SEO Description API with Avibe and Avision integration"
```

Или более подробный коммит:

```bash
git commit -m "Add FastAPI REST API for product SEO descriptions

- Integrated Avibe (text model) for SEO generation
- Integrated Avision (vision model) for image analysis
- Added comprehensive documentation
- Added tests and examples
- Production-ready code with validation and error handling"
```

### Шаг 4: Создайте репозиторий на GitHub (если еще не создан)

1. Откройте https://github.com/new
2. Введите название репозитория (например: `product-seo-api`)
3. Выберите Public или Private
4. **НЕ** добавляйте README, .gitignore, license (они уже есть)
5. Нажмите "Create repository"

### Шаг 5: Подключите remote (если еще не подключен)

Замените `YOUR_USERNAME` и `YOUR_REPO` на ваши данные:

```bash
# Проверьте текущие remotes
git remote -v

# Если remote не настроен, добавьте:
git remote add origin https://github.com/YOUR_USERNAME/YOUR_REPO.git

# Или если используете SSH:
git remote add origin git@github.com:YOUR_USERNAME/YOUR_REPO.git
```

### Шаг 6: Отправьте код на GitHub

```bash
# Первая отправка
git push -u origin main

# Или если ветка называется master:
git push -u origin master
```

Если попросит авторизацию:
- **Username**: ваш GitHub username
- **Password**: Personal Access Token (не пароль!)

---

## 🔑 Создание Personal Access Token (если нужно)

1. Откройте: https://github.com/settings/tokens
2. Нажмите "Generate new token" → "Generate new token (classic)"
3. Выберите срок действия и права:
   - ✅ `repo` (полный доступ к репозиториям)
4. Нажмите "Generate token"
5. **Скопируйте токен** (он больше не будет показан!)
6. Используйте токен вместо пароля при push

---

## 📝 Полный пример команд

```bash
# 1. Перейти в директорию проекта
cd /home/user/Desktop/BakaiMarket/old/Avito

# 2. Проверить статус
git status

# 3. Добавить все файлы
git add .

# 4. Проверить что добавлено (vibe/ и vision/ НЕ должны быть в списке)
git status

# 5. Создать коммит
git commit -m "Add Product SEO Description API with Avibe and Avision integration"

# 6. Добавить remote (замените YOUR_USERNAME и YOUR_REPO)
git remote add origin https://github.com/YOUR_USERNAME/YOUR_REPO.git

# 7. Отправить на GitHub
git push -u origin main
```

---

## ✅ Проверка

После успешного push:

1. Откройте ваш репозиторий на GitHub
2. Вы должны увидеть все файлы **КРОМЕ** папок `vibe/` и `vision/`
3. Должен быть файл `MODELS_README.md` с инструкциями по загрузке моделей

---

## 📦 Что будет загружено

✅ **Будет загружено:**
- `main.py` - FastAPI приложение
- `requirements.txt` - зависимости
- `test_api.py` - тесты
- `example_client.py` - примеры
- `frontend_example.html` - HTML интерфейс
- Вся документация (*.md файлы)
- Скрипты (*.sh файлы)
- `.gitignore`
- `app.py`, `avibe.py`, `avision.py` (ваши оригинальные файлы)
- `templates/` - HTML шаблоны
- `car5.jpeg` - тестовое изображение

❌ **НЕ будет загружено (в .gitignore):**
- `vibe/` - модели Avibe (~10 GB)
- `vision/` - модели Avision (~12 GB)
- `__pycache__/` - кэш Python
- `.venv/`, `venv/` - виртуальные окружения
- `*.log` - логи
- `.env` - переменные окружения

---

## 🔄 Последующие обновления

После первого push, для обновлений используйте:

```bash
# 1. Добавить изменения
git add .

# 2. Создать коммит
git commit -m "Update: описание изменений"

# 3. Отправить на GitHub
git push
```

---

## 🌿 Работа с ветками (опционально)

```bash
# Создать новую ветку для разработки
git checkout -b develop

# Внести изменения, закоммитить
git add .
git commit -m "Add new feature"

# Отправить ветку на GitHub
git push -u origin develop

# Вернуться на main
git checkout main

# Слить изменения из develop
git merge develop
git push
```

---

## 📊 Размер репозитория

- **С моделями**: ~22 GB ❌ (слишком большой для GitHub)
- **Без моделей**: ~50-100 MB ✅ (нормально для GitHub)

Поэтому модели в `.gitignore` и не загружаются!

---

## 🆘 Решение проблем

### Проблема: "remote origin already exists"

```bash
# Удалить существующий remote
git remote remove origin

# Добавить новый
git remote add origin https://github.com/YOUR_USERNAME/YOUR_REPO.git
```

### Проблема: "failed to push some refs"

```bash
# Сначала получить изменения с GitHub
git pull origin main --rebase

# Затем отправить
git push origin main
```

### Проблема: Случайно добавили модели в коммит

```bash
# Удалить из staging area
git rm -r --cached vibe/
git rm -r --cached vision/

# Закоммитить изменения
git commit -m "Remove models from git tracking"

# Отправить
git push
```

---

## 📝 README для GitHub

Файл `README.md` уже создан и будет отображаться на главной странице репозитория с:
- Описанием проекта
- Инструкциями по установке
- Примерами использования
- Ссылками на документацию

---

**Готово!** Теперь ваш проект будет на GitHub, и другие смогут его клонировать и использовать (после загрузки моделей).

🎉 **Удачи!**


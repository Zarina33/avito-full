#!/bin/bash

echo "============================================================"
echo "🚀 Загрузка проекта на GitHub"
echo "============================================================"
echo ""

# Проверка что мы в git репозитории
if [ ! -d .git ]; then
    echo "❌ Это не git репозиторий!"
    echo "Инициализируйте git: git init"
    exit 1
fi

echo "📋 Текущий статус Git:"
echo ""
git status
echo ""

# Проверка что модели НЕ будут добавлены
if git status | grep -q "vibe/\|vision/"; then
    echo "⚠️  ВНИМАНИЕ: Папки с моделями будут добавлены в Git!"
    echo "Проверьте .gitignore"
    exit 1
fi

echo "✅ Модели исключены из Git (правильно!)"
echo ""

read -p "Добавить все файлы? (y/n) " -n 1 -r
echo
if [[ ! $REPLY =~ ^[Yy]$ ]]; then
    echo "Отменено"
    exit 0
fi

# Добавить все файлы
echo "📦 Добавление файлов..."
git add .

echo ""
echo "📝 Создание коммита..."
read -p "Введите сообщение коммита: " commit_message

if [ -z "$commit_message" ]; then
    commit_message="Add Product SEO Description API"
fi

git commit -m "$commit_message"

echo ""
echo "🔗 Проверка remote..."
if ! git remote | grep -q "origin"; then
    echo "⚠️  Remote 'origin' не настроен!"
    echo ""
    echo "Настройте remote:"
    echo "  git remote add origin https://github.com/YOUR_USERNAME/YOUR_REPO.git"
    echo ""
    echo "Затем запустите:"
    echo "  git push -u origin main"
    exit 0
fi

echo "✅ Remote настроен:"
git remote -v
echo ""

read -p "Отправить на GitHub? (y/n) " -n 1 -r
echo
if [[ $REPLY =~ ^[Yy]$ ]]; then
    echo "🚀 Отправка на GitHub..."
    git push
    echo ""
    echo "✅ Готово!"
else
    echo "Отменено. Отправьте вручную: git push"
fi

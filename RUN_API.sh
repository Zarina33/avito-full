#!/bin/bash

# ============================================================================
# Скрипт запуска Product SEO Description API
# ============================================================================

echo "============================================================"
echo "🚀 Product SEO Description API - Запуск"
echo "============================================================"
echo ""

# Проверка Python
if ! command -v python3 &> /dev/null; then
    echo "❌ Python3 не найден!"
    echo "Установите Python 3.8+ и попробуйте снова"
    exit 1
fi

echo "✅ Python найден: $(python3 --version)"
echo ""

# Проверка наличия моделей
echo "🔍 Проверка наличия моделей..."

if [ ! -d "./vibe/models" ]; then
    echo "⚠️  Модель Avibe не найдена: ./vibe/models"
    echo "Убедитесь, что модели загружены"
fi

if [ ! -d "./vision/models" ]; then
    echo "⚠️  Модель Avision не найдена: ./vision/models"
    echo "Убедитесь, что модели загружены"
fi

echo ""

# Проверка зависимостей
echo "📦 Проверка зависимостей..."
if ! python3 -c "import fastapi" &> /dev/null; then
    echo "⚠️  FastAPI не установлен"
    echo "Установите зависимости: pip install -r requirements.txt"
    read -p "Установить сейчас? (y/n) " -n 1 -r
    echo
    if [[ $REPLY =~ ^[Yy]$ ]]; then
        pip install -r requirements.txt
    else
        exit 1
    fi
fi

echo "✅ Зависимости установлены"
echo ""

# Запуск API
echo "============================================================"
echo "🎉 Запуск API сервера..."
echo "============================================================"
echo ""
echo "📍 API будет доступен по адресу:"
echo "   http://localhost:8000"
echo ""
echo "📍 Документация:"
echo "   http://localhost:8000/docs"
echo ""
echo "📍 Health Check:"
echo "   http://localhost:8000/health"
echo ""
echo "Нажмите Ctrl+C для остановки"
echo ""
echo "============================================================"
echo ""

# Запуск uvicorn
uvicorn main:app --reload --host 0.0.0.0 --port 8000


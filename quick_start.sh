#!/bin/bash
echo "🚀 Запуск Product SEO Description API..."
echo ""
echo "📍 API будет доступен:"
echo "   http://localhost:8000/docs"
echo ""
uvicorn main:app --reload --host 0.0.0.0 --port 8000

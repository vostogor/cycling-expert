# Веб-интерфейс Cycling Expert

Готовый интерфейс для уже существующего FastAPI. Не заменяет `app/main.py`,
модели, пайплайн и тесты. Новые зависимости не требуются.

## Установка и запуск на macOS

Распакуйте архив в корень репозитория `cycling-expert`. Например, если
архив находится в папке Downloads:

```bash
cd ~/Projects/cycling-expert
unzip -n ~/Downloads/cycling-expert-ui.zip
source .venv/bin/activate
```

Убедитесь, что Ollama запущена. Если FastAPI уже запущен на порту 8000,
остановите его в соответствующем терминале сочетанием Ctrl+C.
Запустите новый модуль:

```bash
python -m uvicorn app.web:app --host 127.0.0.1 --port 8000
```

Откройте в браузере:

- http://127.0.0.1:8000 — интерфейс;
- http://127.0.0.1:8000/cycling — альтернативный адрес интерфейса;
- http://127.0.0.1:8000/docs — документация существующего API.

Страница использует реальные запросы GET /health и POST /ask. Версия,
возвращаемая моделью, отображается в блоке ответа. Статус API доступно
означает доступность FastAPI, а не проверку Ollama.

## Проверка и коммит

Проверьте несколько вопросов через страницу, затем в другом терминале:

```bash
cd ~/Projects/cycling-expert
source .venv/bin/activate
python -m pytest -v
git status
git add app/web.py app/web_assets README_UI.md
git commit -m "Add Cycling Expert web interface"
git push
```

Если изображение планируется публиковать, убедитесь в наличии разрешения
на его использование.

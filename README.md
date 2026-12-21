# Cycling Expert

Учебный проект по дисциплине
«Жизненный цикл ML и LLM моделей».

## 1. О проекте

Cycling Expert — локальный интеллектуальный помощник
по профессиональному шоссейному велоспорту.

Целевая аудитория: начинающие болельщики и любители
велоспорта.

Тип задачи: Question Answering (QA).

Вариант реализации: А — локальная LLM.

## 2. Архитектура

Вопрос пользователя → FastAPI → поиск TF-IDF →
база знаний → формирование контекста →
Qwen3 через Ollama → ответ пользователю.

Для управления жизненным циклом модели используются
MLflow, Apache Airflow, Docker, pytest и GitHub Actions.

Реализованы три версии:

- Baseline — LLM без базы знаний.
- RAG v1 — LLM с тематической базой знаний.
- RAG v2 — RAG с улучшенным системным промптом.

Целевая версия приложения — RAG v2.

## 3. Данные и качество

База знаний содержит 70 записей по семи категориям
шоссейного велоспорта.

Основной eval-набор содержит 30 вопросов.
Дополнительный контрольный набор — 10 вопросов.

Оценивание проводится по рубрике с использованием
бинарной шкалы: 0 или 1.

Основная метрика — Accuracy.
Порог качества — 80%.

| Метрика | Baseline | RAG v1 | RAG v2 |
|---|---:|---:|---:|
| Accuracy | 13,33% | 76,67% | 80,00% |
| Корректных ответов | 4/30 | 23/30 | 24/30 |
| Средняя задержка, с | 10,20 | 6,39 | 5,47 |
| Quality Gate | FAIL | FAIL | PASS |

На дополнительном контрольном наборе RAG v1
показала 70%, RAG v2 — 80%.

Результаты экспериментов сохранены в artifacts/.

## 4. Требования к окружению

Проект разработан и проверен на MacBook Air M1
с 8 ГБ оперативной памяти.

Основные компоненты:

- Python 3.13.7;
- Ollama;
- Qwen3:1.7b;
- MLflow 3.18.2;
- Apache Airflow 3.4.1;
- Docker Desktop;
- Git.

GPU, платный API и облачный сервер не требуются.

## 5. Установка

Клонировать репозиторий:

```bash
git clone https://github.com/vostogor/cycling-expert.git
cd cycling-expert
```

Репозиторий приватный. Необходим предоставленный доступ.

Создать виртуальное окружение и установить зависимости:

```bash
python3.13 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt -r requirements-test.txt
cp .env.example .env
```

Установить и запустить Ollama, затем загрузить модель:

```bash
ollama pull qwen3:1.7b
ollama list
```

## 6. Оценивание и тестирование

Проверка данных:

```bash
python -m pipeline.validate_data
```

Проверка сохранённых результатов RAG v2:

```bash
EVAL_VERSION=v2 QUALITY_THRESHOLD=0.8 \
python -m eval.calculate_metrics
```

Ожидаемый результат: Quality Gate PASS.

Проверка исторической версии RAG v1:

```bash
EVAL_VERSION=v1 QUALITY_THRESHOLD=0.8 \
python -m eval.calculate_metrics
```

Ожидаемый результат: Quality Gate FAIL.

Запуск автоматических тестов:

```bash
python -m pytest -v
```

Ожидаемый результат: 11 пройденных тестов.

Для повторной генерации ответов предусмотрены скрипты:

```bash
python -m eval.run_evaluation
python -m eval.run_evaluation_v2
python -m eval.run_holdout
```

Повторные эксперименты рекомендуется проводить в отдельной
копии репозитория, чтобы сохранить исторические результаты.

Смысловая оценка ответов выполнялась по рубрике с помощью
ChatGPT. Quality Gate автоматически рассчитывается
по сохранённым оценкам, а не самостоятельно оценивает
новые ответы языковой модели.

## 7. MLflow и pipeline

Запустить MLflow в отдельном терминале:

```bash
source .venv/bin/activate
mlflow server --host 127.0.0.1 --port 5001 \
  --backend-store-uri sqlite:///mlflow.db
```

Интерфейс: http://127.0.0.1:5001

Эксперимент: Cycling Expert.

Зарегистрированная модель: CyclingExpert.

- Version 1 — Baseline.
- Version 2 — RAG v1.
- Version 3 — RAG v2.

Для регистрации моделей предусмотрены скрипты
eval/register_models.py и eval/register_rag_v2.py.
Их повторный запуск создаёт новые версии в Registry.

Запуск пайплайна при работающем MLflow:

```bash
EVAL_VERSION=v2 python -m pipeline.run_pipeline
```

Пайплайн проверяет данные, регистрирует метрики
в MLflow и выполняет Quality Gate.

## 8. Apache Airflow

Airflow устанавливается в отдельное виртуальное окружение:

```bash
python3.13 -m venv ~/.venvs/cycling-airflow
source ~/.venvs/cycling-airflow/bin/activate
pip install apache-airflow==3.4.1
```

Из корневой папки репозитория выполнить:

```bash
export AIRFLOW_HOME="$HOME/airflow-cycling"
export CYCLING_PROJECT_DIR="$PWD"
export AIRFLOW__CORE__DAGS_FOLDER="$PWD/dags"
export AIRFLOW__CORE__LOAD_EXAMPLES=False
export AIRFLOW__API__HOST=127.0.0.1
airflow standalone
```

Интерфейс: http://127.0.0.1:8080

DAG: cycling_expert_pipeline.

Последовательность задач:

validate_data → log_experiment →
quality_gate → release_allowed.

Подтверждены успешный запуск RAG v2 и блокировка RAG v1.

Release allowed является учебным подтверждением допуска
модели по метрике, а не автоматическим развёртыванием.

## 9. Запуск API

Активировать основное окружение:

```bash
source .venv/bin/activate
CYCLING_VERSION=rag_v2 python -m uvicorn app.main:app \
  --host 127.0.0.1 --port 8000
```

Swagger UI: http://127.0.0.1:8000/docs

Эндпоинты:

- GET /health — доступность API.
- GET /version — текущая версия модели.
- POST /ask — ответ на вопрос.

Примеры запросов:

```bash
curl http://127.0.0.1:8000/health
curl http://127.0.0.1:8000/version
```

```bash
curl -X POST http://127.0.0.1:8000/ask \
  -H "Content-Type: application/json" \
  -d '{"question":"Что такое пелотон?"}'
```

Ответ содержит request_id, question, answer и version.

Допустимая длина вопроса — от 1 до 2000 символов.
Нарушение ограничения приводит к HTTP 422.

## 10. Docker

Ollama должна работать на основном компьютере.

Сборка образа:

```bash
docker build -t cycling-expert:v4 .
```

Запуск:

```bash
docker run -d --rm --name cycling-expert-test \
  -p 127.0.0.1:8001:8000 \
  -e CYCLING_VERSION=rag_v2 cycling-expert:v4
```

Swagger UI: http://127.0.0.1:8001/docs

Проверка контейнера:

```bash
curl http://127.0.0.1:8001/health
curl http://127.0.0.1:8001/version
docker logs --tail 10 cycling-expert-test
```

Остановка:

```bash
docker stop cycling-expert-test
```

## 11. CI и управление версиями

GitHub Actions автоматически запускает тесты
и Quality Gate при push в main и pull request.

Конфигурация: .github/workflows/ci.yml.

Для выбора модели используется CYCLING_VERSION:

- baseline;
- rag;
- rag_v2.

Откат выполняется переключением CYCLING_VERSION
и повторным запуском приложения или контейнера.

Baseline и RAG v1 сохранены для учебного сравнения
и демонстрации переключения версий. Они не прошли
порог качества 80%.

## 12. Мониторинг и безопасность

В логах обработки вопросов фиксируются:

- request_id;
- версия модели;
- статус выполнения;
- время ответа;
- длина входного и выходного текста в символах.

При ошибке или превышении порога задержки в 15 секунд
выводится предупреждение.

Подтверждена корректная обработка тестовой попытки
Prompt Injection: модель отказалась отвечать
на вопрос вне базы знаний.

Текст вопроса и ответа не записывается в прикладной лог API.
Секреты и реальные персональные данные не используются.

## 13. Типичные ошибки

- Ollama недоступна: проверить запуск и наличие модели
  командой ollama list.
- Порт занят: проверить, не запущен ли другой экземпляр
  сервиса.
- Quality Gate FAIL: проверить EVAL_VERSION и метрики,
  не снижая порог качества.
- Контейнер не получает ответ: проверить доступность Ollama
  и адрес host.docker.internal.
- Высокая задержка: снизить нагрузку на компьютер и
  при необходимости запускать сервисы последовательно.

## 14. Ограничения

- Небольшой eval-набор.
- Оценивание с помощью ChatGPT не является независимой
  экспертной разметкой.
- Возможны фактические ошибки и необоснованные отказы.
- TF-IDF ограниченно обрабатывает синонимы.
- Нет поиска актуальной информации в интернете.
- Скорость ответа зависит от нагрузки на компьютер.
- Успешный тест Prompt Injection не гарантирует
  устойчивость ко всем атакам.
- Промышленное развёртывание не выполнялось.

## 15. Структура репозитория

- app/ — модельные реализации и FastAPI.
- data/ — база знаний и источники.
- eval/ — эксперименты, рубрика и наборы вопросов.
- pipeline/ — автоматизированные проверки.
- dags/ — DAG Airflow.
- tests/ — автоматические тесты.
- artifacts/ — результаты и скриншоты.
- project_passport.md — паспорт проекта.
- Dockerfile — сборка контейнера.
- .github/workflows/ — непрерывная интеграция.

## 16. Перспективы развития

Расширение базы знаний, улучшение поиска и создание
ИИ-агента с поддержкой внешних инструментов.
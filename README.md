# Flask + Celery Upscale API

Сервис для апскейлинга изображений с использованием:

* Flask
* Celery
* Redis
* OpenCV DNN Super Resolution
* модели EDSR_x2.pb

---

# Возможности

* POST `/upscale` — загрузка изображения
* GET `/tasks/<task_id>` — статус задачи
* GET `/processed/<file>` — получение обработанного изображения

Особенности:

* модель загружается только один раз
* исходные изображения не сохраняются на диск
* обработка выполняется асинхронно через Celery
* приложение полностью контейнеризировано

---

# Структура проекта

```text
project/
├── app/
│   ├── __init__.py
│   ├── routes.py
│   ├── tasks.py
│   ├── upscale.py
│   ├── celery_app.py
│   ├── storage.py
│   └── config.py
├── tests/
├── processed/
├── requirements.txt
├── Dockerfile
├── docker-compose.yml
├── run.py
└── EDSR_x2.pb
```

---

# Установка

## Локальный запуск

```bash
pip install -r requirements.txt

python run.py

celery -A tasks.celery worker --loglevel=info
```

---

## Docker

```bash
docker compose up --build
```

---

# API

## POST /upscale

Загрузка изображения.

### Пример

```bash
curl -X POST \
  -F "file=@image.jpg" \
  http://localhost:5000/upscale
```

### Ответ

```json
{
  "task_id": "123"
}
```

---

## GET /tasks/<task_id>

Получение статуса задачи.

### Пример

```bash
curl http://localhost:5000/tasks/123
```

### Ответ

```json
{
  "task_id": "123",
  "status": "SUCCESS",
  "file": "/processed/result.jpg"
}
```

---

## GET /processed/<file>

Получение обработанного файла.

### Пример

```bash
curl http://localhost:5000/processed/result.jpg --output result.jpg
```

---

# Ключевая оптимизация

Модель загружается один раз при старте процесса:

```python
sr = cv2.dnn_superres.DnnSuperResImpl_create()
sr.readModel("EDSR_x2.pb")
sr.setModel("edsr", 2)
```

Это значительно ускоряет обработку.

---

# Тесты

```bash
pytest
```

---

# Используемые технологии

* Flask
* Celery
* Redis
* OpenCV
* Docker
* Pytest

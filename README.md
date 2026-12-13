# Task Manager API

REST API для управления задачами на FastAPI и Pydantic.

## Требования

- Python 3.12+

## Установка и запуск

```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
uvicorn main:app --reload
```

После запуска документация Swagger доступна по адресу: `http://127.0.0.1:8000/docs`

## Эндпоинты

- `POST /tasks` — создать задачу
- `GET /tasks` — получить все задачи
- `GET /tasks/{task_id}` — получить задачу по ID
- `PUT /tasks/{task_id}` — обновить задачу
- `DELETE /tasks/{task_id}` — удалить задачу
- `GET /tasks/status/{status}` — получить задачи по статусу (`todo`, `in_progress`, `done`)

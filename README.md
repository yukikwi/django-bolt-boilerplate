# django-bolt-boilerplate

A minimal Django-Bolt starter created as a uv project.

## Features

- uv-powered Python project and dependency workflow.
- Django 5 project configured for Django-Bolt.
- Django-Bolt class-based API views.
- App-scoped API prefix using `BoltAPI(prefix="/api/missions")`.
- Mission API endpoints under `/api/missions`.
- Split serializer modules:
  - `missions/serializers_request.py`
  - `missions/serializers_response.py`
- Shared app helpers in `missions/utilities.py`.
- Serialized dictionary API responses instead of templates.
- OpenAPI/Scalar docs for the missions API.
- Django admin registration for mission data.
- SQLite database for local development.
- Celery integration with Redis broker support.
- Django database-backed Celery task results via `django-celery-results`.
- Example Celery tasks in `missions/tasks.py`.

## Run

```bash
uv sync
uv run python manage.py migrate
uv run python manage.py runbolt --dev
```

## Celery

This project includes Celery with Redis as the default broker and Django DB-backed task results.

Start Redis locally, then run a worker in a separate terminal:

```bash
redis-server
uv run celery -A config worker -l info
```

Optional environment overrides:

```bash
export CELERY_BROKER_URL=redis://localhost:6379/0
export CELERY_RESULT_BACKEND=django-db
```

Example task call from Django shell:

```bash
uv run python manage.py shell -c "from missions.tasks import count_missions; print(count_missions.delay().id)"
```

Open:

- Example serialized API response: http://127.0.0.1:8000/api/missions/status
- Mission list: http://127.0.0.1:8000/api/missions
- API schema/docs: http://127.0.0.1:8000/api/missions/schema/scalar

## Create sample data

```bash
curl -X POST http://127.0.0.1:8000/api/missions \
  -H 'Content-Type: application/json' \
  -d '{"name":"Artemis II","description":"First crewed Artemis mission"}'
```

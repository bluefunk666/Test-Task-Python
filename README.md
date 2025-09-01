# Менеджер задач

API для управления задачами с CRUD операциями.

## Возможности

- ✅ Полный CRUD для задач
- ✅ Валидация данных (Pydantic)
- ✅ Автоматическая документация (Swagger/OpenAPI)
- ✅ Тестирование (pytest + Gauge BDD)
- ✅ Docker контейнеризация

## Технологии

- **FastAPI** - веб-фреймворк
- **Pydantic** - валидация данных
- **Gauge** - BDD тестирование
- **pytest** - модульное тестирование
- **Docker** - контейнеризация

## Модель задачи

```json
{
  "id": "uuid",
  "title": "Название задачи",
  "description": "Описание задачи",
  "status": "created|in_progress|completed",
  "created_at": "datetime",
  "updated_at": "datetime"
}
```

## Установка зависимостей
- pip install -r requirements.txt

# Запуск приложения
- python -m app.main

# Сборка и запуск
- docker-compose up --build

## Тестирование 
# pytest тесты
- pytest tests/

# Gauge BDD тесты
- gauge run specs/
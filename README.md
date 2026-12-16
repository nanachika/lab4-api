# Лабораторная работа 4 — API-проект на Django REST Framework

Отдельный Django-проект (отдельный репозиторий) для **части 1** лабораторной работы:
read-only API со списком объектов `Women` и их категориями `Category`.

## Что реализовано

- Проект `drfsite`, приложение `women`.
- Модели:
  - `Category`: `name` (строка, индексируемое поле);
  - `Women`: `title`, `content`, `time_create`, `time_update`, `is_published`,
    `cat` (`ForeignKey` на `Category`, `on_delete=PROTECT`, допускает `NULL`).
- Модели зарегистрированы в административной панели.
- Подключён `djangorestframework`.
- Сериализатор `WomenSerializer` отдаёт `id`, `title`, `content`, `cat_id`,
  `cat_name`, `is_published`, `time_create`, `time_update`.
- Read-only представление `WomenAPIView(generics.ListAPIView)`.
- Маршрут: `GET /api/v1/womenlist/`.
- Тесты API в `women/tests.py`.
- Демонстрационные данные: фикстура `women/fixtures/women_demo.json`.

## Запуск

PowerShell из каталога `lab4_api`:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python manage.py migrate
python manage.py loaddata women_demo
python manage.py runserver 8001
```

Порт `8001` указан, чтобы API не конфликтовал с проектом электронного журнала
(`edu_journal`), который обычно запускается на `8000`. Если запускать API
отдельно, можно использовать и стандартный `8000`.

Проверка эндпоинта:

```text
http://127.0.0.1:8001/api/v1/womenlist/
```

Ответ — JSON-список, например:

```json
[
  {
    "id": 1,
    "title": "Анна",
    "content": "Демонстрационная запись из фикстуры.",
    "cat_id": 1,
    "cat_name": "Классика",
    "is_published": true,
    "time_create": "2026-12-16T13:00:00+03:00",
    "time_update": "2026-12-16T13:00:00+03:00"
  }
]
```

## Админ-панель

```powershell
python manage.py createsuperuser
python manage.py runserver 8001
```

Открыть `http://127.0.0.1:8001/admin/` и заполнить категории и записи `Women`
можно также через админку (фикстура `women_demo` не обязательна).

## Проверка

```powershell
python manage.py check
python manage.py test
```

## Часть 2 (интеграция)

Выполнена в проекте `edu_journal` из лабораторных 1–3 (отдельный репозиторий):
добавлена страница `/api/women/` (`journal.views.api_women`,
`journal/templates/journal/api_women.html`), которая получает данные с
`http://127.0.0.1:8001/api/v1/womenlist/`, выводит их таблицей и показывает
сообщение при недоступности API. Адрес API задаётся настройкой
`LAB4_API_URL` в `edu_journal/edu_journal/settings.py`.

Запустите API на порту `8001`, затем журнал на порту `8000` и откройте
`http://127.0.0.1:8000/api/women/`.

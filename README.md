
# Event Planner (Django) — Project Skeleton

Этот репозиторий содержит минимальную структуру Django-проекта для планирования событий
с настройками уведомлений. Данные в проекте хранятся прямо в коде (списки/словарьи), без БД.

## Что есть в проекте
- Простое Django-приложение `events`
- Данные: `events/data.py` — список `EVENTS` с примерами
- Формы, представления, шаблоны, статика
- Тесты (basic)
- management command `send_notifications` — демонстрация отправки уведомлений (печатает в консоль)

## Установка и запуск (локально)

1. Клонируйте репозиторий или распакуйте архив.

2. Создайте виртуальное окружение и активируйте его:
```bash
python -m venv venv
# macOS / Linux
source venv/bin/activate
# Windows PowerShell
venv\Scripts\Activate.ps1
```

3. Установите зависимости:
```bash
pip install -r requirements.txt
```

4. Убедитесь, что папка виртуального окружения `venv/` добавлена в `.gitignore`.

5. Запустите локальный сервер:
```bash
python manage.py runserver
```
Откройте http://127.0.0.1:8000/ чтобы увидеть список событий.

## Команды git (рекомендуемая последовательность)
```bash
git init
git add .
git commit -m "Initial commit: project skeleton for Event Planner"
# Создайте репозиторий на GitHub и добавьте remote, затем:
git remote add origin git@github.com:USERNAME/event-planner.git
git branch -M main
git push -u origin main
```

## Тестирование
```bash
python manage.py test
```

## Публикация на GitHub
1. Создайте новый репозиторий на GitHub (через веб или `gh repo create`).
2. Следуйте командам выше для пуша.

---

Если хотите — я могу:
- добавить полноценную модель с миграциями и сохранением в SQLite/Postgres;
- настроить отправку email-уведомлений (SMTP) или интеграцию с Celery;
- создать репозиторий на GitHub и запушить (нужен ваш доступ/токен).

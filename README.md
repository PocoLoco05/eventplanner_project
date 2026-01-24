
# Планировщик событий. Лаборатоная №2

Репозиторий содержит структуру Django-проекта для планирования событий
с настройками уведомлений.

## Что есть в проекте
- Простое Django-приложение `events`
- Данные: `events/data.py` — список `EVENTS` с примерами
- Формы, представления, шаблоны, статика
- Переключение языка с использованием Cookie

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

from datetime import datetime, timedelta
from django.utils import timezone
# Sample in-code data: list of event dicts
EVENTS = [
    {
        'id': 1,
        'title': 'Встреча команды',
        'description': 'Обсуждение спринта и планов.',
        'start': timezone.now() + timedelta(days=1),
        'notify_before_minutes': 60,
        'notify': True,
        'created_by': 'admin',
    },
    {
        'id': 2,
        'title': 'День рождения коллеги',
        'description': 'Подарить открытку и торт.',
        'start': timezone.now() + timedelta(days=7),
        'notify_before_minutes': 1440,
        'notify': False,
        'created_by': 'ivan',
    },
]
_next_id = 3

def add_event(event):
    global _next_id
    event['id'] = _next_id
    _next_id += 1
    EVENTS.append(event)
    return event

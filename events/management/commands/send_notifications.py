
from django.core.management.base import BaseCommand
from ... import data
from datetime import datetime, timedelta

class Command(BaseCommand):
    help = 'Пример: пройтись по событиям и вывести, кому нужно отправить уведомления (демонстрация)'

    def handle(self, *args, **options):
        now = datetime.now()
        for ev in data.EVENTS:
            if not ev.get('notify'):
                continue
            notify_time = ev['start'] - timedelta(minutes=ev.get('notify_before_minutes', 0))
            if now >= notify_time and now <= ev['start']:
                # Здесь можно подключить отправку email / push / SMS
                self.stdout.write(self.style.SUCCESS(f"Notify for event {ev['id']}: {ev['title']} (starts {ev['start']})"))
            else:
                self.stdout.write(f"Skip: {ev['id']} (notify_time {notify_time})")

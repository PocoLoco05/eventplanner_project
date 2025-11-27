
from django.test import TestCase
from django.urls import reverse

class EventsViewTests(TestCase):
    def test_list_view(self):
        resp = self.client.get(reverse('events:list'))
        self.assertEqual(resp.status_code, 200)
        self.assertContains(resp, 'Event Planner')

    def test_create_form_get(self):
        resp = self.client.get(reverse('events:create'))
        self.assertEqual(resp.status_code, 200)
        self.assertContains(resp, 'Создать событие')

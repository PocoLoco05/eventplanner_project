
from django.urls import path
from . import views

app_name = 'events'

urlpatterns = [
    path('', views.list_events, name='list'),
    path('events/<int:event_id>/', views.event_detail, name='detail'),
    path('events/new/', views.create_event, name='create'),
]

from django import forms
from django.utils import timezone

class EventForm(forms.Form):
    title = forms.CharField(label='Название', max_length=200)
    description = forms.CharField(label= 'Описание', widget=forms.Textarea, required=False)
    start = forms.DateTimeField(
        label='Начало (YYYY-MM-DD HH:MM)',
        input_formats=['%Y-%m-%d %H:%M']
    )
    notify = forms.BooleanField(label = 'Предупредить',required=False, initial=True)
    notify_before_minutes = forms.IntegerField(label = 'За сколько минут до события',initial=60, min_value=0)
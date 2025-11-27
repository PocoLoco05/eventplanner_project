
from django import forms
from datetime import datetime

class EventForm(forms.Form):
    title = forms.CharField(label='Название', max_length=200)
    description = forms.CharField(widget=forms.Textarea, required=False)
    start = forms.DateTimeField(label='Начало (YYYY-MM-DD HH:MM)', input_formats=['%Y-%m-%d %H:%M'])
    notify = forms.BooleanField(required=False, initial=True)
    notify_before_minutes = forms.IntegerField(initial=60, min_value=0)

    def clean_start(self):
        start = self.cleaned_data['start']
        if start < datetime.now():
            raise forms.ValidationError("Время начала не может быть в прошлом.")
        return start

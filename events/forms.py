from django import forms
from django.utils import timezone
from django.utils.translation import gettext_lazy as _

# class EventForm(forms.Form):
#     title = forms.CharField(label='Название', max_length=200)
#     description = forms.CharField(label= 'Описание', widget=forms.Textarea, required=False)
#     start = forms.DateTimeField(
#         label='Начало (YYYY-MM-DD HH:MM)',
#         input_formats=['%Y-%m-%d %H:%M']
#     )
#     notify = forms.BooleanField(label = 'Предупредить',required=False, initial=True)
#     notify_before_minutes = forms.IntegerField(label = 'За сколько минут до события',initial=60, min_value=0)
#


class EventForm(forms.Form):
    title = forms.CharField(
        label=_("Название"),  # перевод
        max_length=200
    )
    description = forms.CharField(
        label=_("Описание"),  # перевод
        widget=forms.Textarea,
        required=False
    )
    start = forms.DateTimeField(
        label=_("Начало (YYYY-MM-DD HH:MM)"),  # перевод
        input_formats=['%Y-%m-%d %H:%M']
    )
    notify = forms.BooleanField(
        label=_("Предупредить"),  # перевод
        required=False,
        initial=True
    )
    notify_before_minutes = forms.IntegerField(
        label=_("За сколько минут до события"),  # перевод
        initial=60,
        min_value=0
    )

    def clean_start(self):
        start = self.cleaned_data['start']
        if start < timezone.now():  # используем timezone-aware
            raise forms.ValidationError(_("Время начала не может быть в прошлом."))
        return start
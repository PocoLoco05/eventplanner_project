
from django.shortcuts import render, redirect
from . import data
from .forms import EventForm
from django.http import Http404

def list_events(request):
    events = sorted(data.EVENTS, key=lambda e: e['start'])
    return render(request, 'events/list.html', {'events': events})

def event_detail(request, event_id):
    ev = next((e for e in data.EVENTS if e['id'] == event_id), None)
    if not ev:
        raise Http404("Event not found")
    return render(request, 'events/detail.html', {'event': ev})

def create_event(request):
    if request.method == 'POST':
        form = EventForm(request.POST)
        if form.is_valid():
            ev = {
                'title': form.cleaned_data['title'],
                'description': form.cleaned_data['description'],
                'start': form.cleaned_data['start'],
                'notify': form.cleaned_data['notify'],
                'notify_before_minutes': form.cleaned_data['notify_before_minutes'],
                'created_by': request.user.username if request.user.is_authenticated else 'guest',
            }
            data.add_event(ev)
            return redirect('events:list')
    else:
        form = EventForm()
    return render(request, 'events/form.html', {'form': form})

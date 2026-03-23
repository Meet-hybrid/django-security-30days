from django.shortcuts import render
from .models import Note

# Create your views here.

def note_list(request):
    notes = Note.objects.filter(is_public=True)
    return render(request, 'notes/note_list.html', {'notes': notes})

def note_detail(request, pk):
    note = Note.objects.filter(pk=pk, is_public=True).first()
    if not note:
        from django.http import Http404
        raise Http404("Note does not exist")
    return render(request, 'notes/note_detail.html', {'note': note})

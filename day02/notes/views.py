from django.shortcuts import render, redirect, get_object_or_404
from django.http import Http404
from .models import Note
from .forms import NoteForm


def note_list(request):
    """Homepage — shows public notes and the create form."""
    notes = Note.objects.filter(is_public=True)
    form = NoteForm()
    return render(request, 'notes/note_list.html', {
        'notes': notes,
        'form': form
    })


def note_create(request):
    """Handle POST request to create a new note."""
    if request.method == 'POST':
        form = NoteForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('note_list')
        # If form is invalid, fall through and show errors
    else:
        form = NoteForm()
    return render(request, 'notes/note_create.html', {'form': form})


def note_detail(request, pk):
    """Show a single public note."""
    note = get_object_or_404(Note, pk=pk, is_public=True)
    return render(request, 'notes/note_detail.html', {'note': note})


def note_edit(request, pk):
    """Edit an existing note."""
    note = get_object_or_404(Note, pk=pk)
    if request.method == 'POST':
        form = NoteForm(request.POST, instance=note)
        if form.is_valid():
            form.save()
            return redirect('note_list')
    else:
        form = NoteForm(instance=note)
    return render(request, 'notes/note_edit.html', {
        'form': form,
        'note': note
    })


def note_delete(request, pk):
    """Delete a note — only via POST, never GET."""
    note = get_object_or_404(Note, pk=pk)
    if request.method == 'POST':
        note.delete()
        return redirect('note_list')
    # If someone tries to DELETE via GET request, show confirmation page
    return render(request, 'notes/note_confirm_delete.html', {'note': note})
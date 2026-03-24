from django import forms
from .models import Note


class NoteForm(forms.ModelForm):
    class Meta:
        model = Note
        fields = ['title', 'content', 'is_public']
        widgets = {
            'title': forms.TextInput(attrs={
                'placeholder': 'Note title...',
                'style': 'width:100%; padding:8px; font-size:16px;'
            }),
            'content': forms.Textarea(attrs={
                'placeholder': 'Write your note here...',
                'rows': 5,
                'style': 'width:100%; padding:8px; font-size:14px;'
            }),
        }
        labels = {
            'is_public': 'Make this note public?'
        }
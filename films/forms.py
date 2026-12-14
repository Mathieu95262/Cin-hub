from django import forms
from .models import Film, Note


class FilmForm(forms.ModelForm):
    class Meta:
        model = Film
        fields = ["titre", "realisateur", "genre", "annee_sortie", "bande_annonce"]

class NoteForm(forms.ModelForm):
    class Meta:
        model = Note
        fields = ["valeur"]
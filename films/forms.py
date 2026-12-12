from django import forms
from .models import Film

class FilmForm(forms.ModelForm):
    class Meta:
        model = Film
        fields = ["titre", "realisateur", "genre", "annee_sortie", "bande_annonce"]
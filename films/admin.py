from django.contrib import admin
from .models import Film
# Register your models here.
@admin.register(Film)
class FilmAdmin(admin.ModelAdmin):
    list_display = ("titre", "realisateur", "annee_sortie", "approuve")
    list_filter = ("approuve",)
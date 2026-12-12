from django.contrib.auth.models import User
from django.core.validators import MinValueValidator, MaxValueValidator
from django.db import models
from django.conf import settings

# Create your models here.
class Film(models.Model):
    titre = models.CharField(max_length=100)
    realisateur = models.CharField(max_length=100)
    genre = models.CharField(max_length=50)
    annee_sortie = models.IntegerField(
        verbose_name="Année de sortie",
        validators=[MinValueValidator(1888)],
    )
    bande_annonce = models.URLField(blank=True)
    approuve = models.BooleanField(default=False)
    cree_le = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.titre

class Note(models.Model):
    film = models.ForeignKey(Film, on_delete=models.CASCADE, related_name="notes")
    utilisateur = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    valeurr = models.IntegerField(validators=[MinValueValidator(1), MaxValueValidator(5)])
    cree_le = models.DateTimeField(auto_now_add=True)

    class Meta:
        constraints = [models.UniqueConstraint(
            fields=["film", "utilisateur"], name="une_note_utilisateur"
        )]

    def __str__(self):
        return f"{self.utilisateur} : {self.film} ({self.valeur}/5)"
from django.urls import path
from . import views

urlpatterns = [
    path("", views.liste_films, name="liste_films"),
    path("film/<int:film_id>/", views.detail_film, name="detail"),
    path("genre/<str:genre>/", views.film_par_genre, name="genre"),
    path("realisateur/<str:nom>/", views.films_par_realisateur, name="realisateur"),
    path("proposer/", views.proposer_film, name="proposer"),
    path("inscription/", views.inscription, name="inscription"),
    path("film/<int:film_id>/noter/", views.noter_film, name="noter_film"),
]
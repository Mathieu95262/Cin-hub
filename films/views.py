from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth import login
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.decorators import login_required
from django.views.decorators.http import require_POST
from django.db.models import Avg, Count

from .models import Film, Note
from .forms import FilmForm, NoteForm


def films_avec_notes():
    return Film.objects.filter(approuve=True).annotate(
        moyenne=Avg("notes__valeur"),
        nb_notes=Count("notes"),
    )


def liste_films(request):
    films = films_avec_notes().order_by("-annee_sortie")
    return render(request, "films/liste_films.html", {"films": films})


def detail_film(request, film_id):
    film = get_object_or_404(Film, id=film_id, approuve=True)
    stats = film.notes.aggregate(moyenne=Avg("valeur"), nb=Count("id"))

    ma_note = None
    if request.user.is_authenticated:
        ma_note = film.notes.filter(utilisateur=request.user).first()

    return render(request, "films/detail.html", {
        "film": film,
        "stats": stats,
        "ma_note": ma_note,
        "form": NoteForm(instance=ma_note),
    })


def film_par_genre(request, genre):
    films = films_avec_notes().filter(genre=genre).order_by("-annee_sortie")
    return render(request, "films/liste_films.html", {"films": films, "titre": genre})


def films_par_realisateur(request, nom):
    films = films_avec_notes().filter(realisateur=nom).order_by("-annee_sortie")
    return render(request, "films/liste_films.html", {"films": films, "titre": nom})


@login_required
def proposer_film(request):
    if request.method == "POST":
        form = FilmForm(request.POST)
        if form.is_valid():
            film = form.save(commit=False)
            film.approuve = False
            film.save()
            return redirect("liste_films")
    else:
        form = FilmForm()
    return render(request, "films/proposer.html", {"form": form})


def inscription(request):
    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect("liste_films")
    else:
        form = UserCreationForm()
    return render(request, "registration/inscription.html", {"form": form})


@login_required
@require_POST
def noter_film(request, film_id):
    film = get_object_or_404(Film, id=film_id, approuve=True)
    form = NoteForm(request.POST)
    if form.is_valid():
        Note.objects.update_or_create(
            film=film,
            utilisateur=request.user,
            defaults={"valeur": form.cleaned_data["valeur"]},
        )
    return redirect("detail", film_id=film.id)
from django.shortcuts import render, get_object_or_404, redirect
from  .models import Film
from .forms import FilmForm
from django .contrib.auth import login
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.decorators import login_required
# Create your views here.

def liste_films(request):
    films = Film.objects.filter(approuve=True)
    films = films.order_by("-annee_sortie")
    return render(request, "films/liste_films.html", {"films": films})


def detail_film(request, film_id):
    film = get_object_or_404(Film, id=film_id, approuve=True)
    return render(request, "films/detail.html", {"film": film})

def film_par_genre(request, genre):
    films = Film.objects.filter(approuve=True, genre=genre)
    return render(request, "films/liste_films.html", {"films": films, "titre": genre})

def films_par_realisateur(request, nom):
    films = Film.objects.filter(approuve=True, realisateur=nom)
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
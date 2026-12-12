import os

import django
from django.core.management import BaseCommand

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'cinehub.settings')
django.setup()

from films.models import Film

FILMS = [
    ("Dunkirk", "Christopher Nolan", "Drame", 2017),
    ("Blade Runner 2049", "Denis Villeneuve", "Science-fiction", 2017),
    ("Black Panther", "Ryan Coogler", "Super-héros", 2018),
    ("Us", "Jordan Peele", "Horreur", 2019),
    ("Parasite", "Bong Joon-ho", "Thriller", 2019),
    ("Tenet", "Christopher Nolan", "Science-fiction", 2020),
    ("Dune", "Denis Villeneuve", "Science-fiction", 2021),
    ("The Suicide Squad", "James Gunn", "Super-héros", 2021),
    ("Black Panther: Wakanda Forever", "Ryan Coogler", "Super-héros", 2022),
    ("Nope", "Jordan Peele", "Horreur", 2022),
    ("Oppenheimer", "Christopher Nolan", "Biopic", 2023),
    ("Guardians of the Galaxy Vol. 3", "James Gunn", "Super-héros", 2023),
    ("Saltburn", "Emerald Fennell", "Thriller", 2023),
    ("Dune: Part Two", "Denis Villeneuve", "Science-fiction", 2024),
    ("Anora", "Sean Baker", "Drame", 2024),
    ("Sinners", "Ryan Coogler", "Horreur", 2025),
    ("Superman", "James Gunn", "Super-héros", 2025),
    ("Mickey 17", "Bong Joon-ho", "Science-fiction", 2025),
    ("Wuthering Heights", "Emerald Fennell", "Drame", 2026),
    ("The Odyssey", "Christopher Nolan", "Aventure", 2026),
]


class Command(BaseCommand):
    help = "Charge les 20 films CinéHub en base"

    def handle(self, *args, **options):
        crees = 0
        for titre, realisateur, genre, annee in FILMS:
            _, cree = Film.objects.get_or_create(
                titre=titre,
                defaults={
                    "realisateur": realisateur,
                    "genre": genre,
                    "annee_sortie": annee,
                    "approuve": True,
                },
            )
            crees += cree
        self.stdout.write(self.style.SUCCESS(f"{crees} film(s) ajouté(s)."))
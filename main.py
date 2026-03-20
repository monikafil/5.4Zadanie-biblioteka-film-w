from datetime import date
import random


# Klasy 

class Movie:
    def __init__(self, title, year, genre, plays=0):
        self.title = title
        self.year = year
        self.genre = genre
        self.plays = plays

    def play(self):
        self.plays += 1

    def __str__(self):
        return f"{self.title} ({self.year})"


class Series(Movie):
    def __init__(self, title, year, genre, season, episode, plays=0):
        super().__init__(title, year, genre, plays)
        self.season = season
        self.episode = episode

    def __str__(self):
        return f"{self.title} S{self.season:02d}E{self.episode:02d}"


# Funkcje pomocnicze 

def get_movies(library):
    """Zwraca listę filmów posortowaną alfabetycznie."""
    return sorted(
        [item for item in library if isinstance(item, Movie) and not isinstance(item, Series)],
        key=lambda x: x.title
    )


def get_series(library):
    """Zwraca listę seriali posortowaną alfabetycznie."""
    return sorted(
        [item for item in library if isinstance(item, Series)],
        key=lambda x: x.title
    )


def search(library, title):
    """Wyszukuje film lub serial po tytule."""
    return [item for item in library if item.title.lower() == title.lower()]


def generate_views(library):
    """Losowo wybiera element i dodaje mu losową liczbę odtworzeń."""
    item = random.choice(library)
    item.plays += random.randint(1, 100)


def run_generate_views(library, times=10):
    for _ in range(times):
        generate_views(library)


def top_titles(library, n=3, content_type="all"):
    """Zwraca najpopularniejsze tytuły."""
    if content_type == "movies":
        items = get_movies(library)
    elif content_type == "series":
        items = get_series(library)
    else:
        items = library

    return sorted(items, key=lambda x: x.plays, reverse=True)[:n]


def add_season(library, title, year, genre, season, episodes):
    """Dodaje cały sezon serialu do biblioteki."""
    for episode in range(1, episodes + 1):
        library.append(Series(title, year, genre, season, episode))


# Program główny

def main():
    library = []

    print("Biblioteka filmów.")

    # Film
    library.append(Movie("Barbie", 2023, "Comedy"))

    # Serial – sezon 1, 3 odcinki
    add_season(library, "Emily in Paris", 2020, "Comedy", season=1, episodes=3)

    # Generowanie odtworzeń
    run_generate_views(library)

    # Data
    today = date.today().strftime("%d.%m.%Y")
    print(f"Najpopularniejsze filmy i seriale dnia {today}")

    # Top 3
    for item in top_titles(library, 3):
        print(f"{item} — {item.plays} odtworzeń")


if __name__ == "__main__":
    main()


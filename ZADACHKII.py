class Movie: 
    def __init__(self, title, director, year, genre, actors, rating):
        self.title = title
        self.director = director
        self.year = year
        self.genre = genre
        self.actors = actors
        self.rating = rating
    
    def update_rating(self, new_rating):
        if 1 <= new_rating <= 10 and new_rating * 2 == int(new_rating * 2):
            self.rating = new_rating
            return True
        else:
            return False

    def get_rating_category(self):
        if self.rating >= 8.5:
            return 'Excellent'
        elif self.rating >= 7:
            return 'Verry Good'
        elif self.rating >= 5.5:
            return 'Good'
        elif self.rating >=4:
            return 'Average'
        else:
            return 'Poor'

movies = [

    Movie('Inception', 'Christopher Nolan', 2010, 'Sci-Fi', ['Leonardo DiCaprio', 'Joseph Gordon-Levitt'], 8.8),

    Movie('The Shawshank Redemption', 'Frank Darabont', 1994, 'Drama', ['Tim Robbins', 'Morgan Freeman'], 9.3),

    Movie('The Dark Knight', 'Christopher Nolan', 2008, 'Action', ['Christian Bale', 'Heath Ledger'], 9.0),

    Movie('Avatar','James Cameron', 2009,'Sci-Fi',['Sam Worthington','Zoe Saldana'],7.8),

    Movie('Titanic','James Cameron',1997,'Romance',['Leonardo DiCaprio','Kate Winslet'],7.8),

]    

def filtered_movies(movies, year, actors):
    found = []

    for movie in movies:
        if movie.year >year:
            for actor in actors:
                if actor in movie.actors:
                    found.append(movie)
                    break
    if len(found) == 0:
        print('No movies.')
    else: 
        found.sort(key=lambda x: x.rating, reverse=True)

        for movie in found:
            print(movie.title, movie.year, movie.actors)

def director_rating_movies(movies, director):
    found = []

    for movie in movies:
        if movie.director == director:
            found.append(movie)
    
    if len(found) == 0:
        print('No movies.')
    else:
        found.sort(key=lambda x: x.rating, reverse=True)

        for movie in found:
            print(movie.title, movie.rating)

def search_by_genre(movies, genre):
    found = []

    for movie in movies:
        if movie.genre == genre and 2000 <= movie.year <= 2025:
            found.append(movie)

    return found

print("Change the rating of the movie:")
print(movies[0].update_rating(9.0))
print(movies[0].get_rating_category())

print('\nMovies after 2000 with actors Leonardo DiCaprio or Morgan Freeman:')
filtered_movies(movies, 2000, ['Leonardo DiCaprio', 'Morgan Freeman'])

print('\nMovies directed by Christopher Nolan sorted by rating:')
director_rating_movies(movies, 'Christopher Nolan')

print('\nMovies of genre Sci-Fi:')
result = search_by_genre(movies, "Sci-Fi")

for movie in result:
    print(movie.title, movie.year)
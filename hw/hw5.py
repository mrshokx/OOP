class Movie:
    def __init__(self, id, title, genre, duration, rating):
        self.id=id
        self.title=title
        self.genre=genre
        self.duration=duration
        self.rating=rating
    def update_rating(self, new_rating):
        self.rating=new_rating
        print(f"Rayting yangilandi. Yangi rayting: {self.rating}")
    def __str__(self):
        return f"Film: {self.title} | Janr: {self.genre} | Davomiyligi: {self.duration} | Rayting: {self.rating}"

film = Movie(id=1, title="Titanic", genre="Drama", duration=195, rating=9.0)
film.update_rating(9.5)
print(film)
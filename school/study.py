print("=== MOVIE RECOMMEND ===")
movie = dict()
movie = {'action' : 'Spiderman', 
         'commedy' : 'Home alone', 
         'mystery' : 'The notebook', 
         'animation' : 'Inside out',
         'horror' : 'Kuntilanak'
    }
print("The recommendation are: ", list(movie.keys()))
genres = input("enter the genre: ").lower()

while genres not in movie:
    print("Genre not found in library!")
    genres = input("Please enter another genre: ").lower()

print("Recommended movie:", movie[genres])
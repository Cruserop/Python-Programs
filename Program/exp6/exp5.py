n = int(input("Enter the number of movies: "))
movies = []

for _ in range(n):
    movie = {}
    movie["name"] = input("Enter the movie name: ")
    movie["year"] = int(input("Enter the release year: "))
    movie["director"] = input("Enter the director name: ")
    movie["cost"] = float(input("Enter the production cost (in million $): "))
    movie["earning"] = float(input("Enter the earnings (in million $): "))
    movies.append(movie)

for movie in movies:
    print(f"Name: {movie['name']}, Year: {movie['year']}, Director: {movie['director']}, Cost: {movie['cost']} million $,Earning: {movie['earning']} million $")

print("Movies released before 2015:")
for movie in movies:
    if movie["year"] < 2015:
        print(movie["name"])

director = input("Enter the director's name to filter movies: ")
print(f"Movies directed by {director}:")
for movie in movies:
    if movie["director"] == director:
        print(movie["name"])
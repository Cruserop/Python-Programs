n = int(input("Enter the number of persons:"))
persons = {}

for _ in range(n):
    name = input("Enter the name: ")
    city = input("Enter the city: ")
    persons[name] = city

print("Names:", list(persons.keys()))

print("Cities:", list(persons.values()))

for name, city in persons.items():
    print(f"{name} lives in {city}")

city_count = {}
for city in persons.values():
    if city in city_count:
        city_count[city] += 1
    else:
        city_count[city] = 1
print("City count:", city_count)
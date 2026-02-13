print("-----EXP-3-----")
cities=[]
tarea=0
with open("city.txt","r") as file:
     city=file.readlines()
for line in city:
     part=line.split()
    
     name=part[0]
     pop=float(part[1])
     area=float(part[2])
     cities.append((name,pop,area))
print("Details of all cities:")
for city in cities:
    print(f"City: {city[0]}, Population: {city[1]} Lakhs, Area: {city[2]} sq KM")
print("\n")
print("Cities with more population than 10 lakhs")
for city in cities:
    if(city[1]>10):
        print(city[0])
for city in cities:
    tarea=tarea+city[2]
print("The total area : ",tarea)
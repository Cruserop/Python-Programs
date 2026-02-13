s1 = set()
s2 = set()
count = 0
y = input("Do you want to input a fruit? (y/n) : ")
while(y == "y" or y == "Y"):
    fruit1 = input("Enter fruit for basket 1 : ")
    s1.add(fruit1)
    fruit2 = input("Enter fruit for basket 2 : ")
    s2.add(fruit2)
    y = input("Do you want to input another fruit? (y/n) : ")

a = s1.intersection(s2)
for i in a:
    count += 1
print("Common fruits = ", count)
count = 0
for i in s1:
    if i not in s2:
        count += 1
print("Unique to basket 1 : ", count)
count = 0
u = s1.union(s2)
for i in u:
    count += 1
print("Unique number of fruits : ", count)
print("\n")
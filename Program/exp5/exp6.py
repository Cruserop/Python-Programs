count = 0
string = input("enter a string:")
s = set()
string = string.split(" ")
for i in string:
    s.add(i)
for i in s:
    count += 1
print("number of uniquewords",count)
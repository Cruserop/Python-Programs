string =input("enter a string:")
sub_string = input("enter a sub_string")
l=[]
count = 0
add = len(sub_string)
for i in range(0, len(string)):
    l.append(string[i:i+add])
    print(l)
for i in l:
    if i == sub_string:
        count += 1
print("number of times=",count)
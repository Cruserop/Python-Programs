print("-----EXP-1-----")
with open("Name.txt","r") as file:
    content=file.readlines()
    c=0
    for name in content:
        c=c+1
    print("Number of names in the file : ",c)
    
c=0
for name in content:
    if name[0].lower() in "aeiou":
      c=c+1
print("Number of names starting with a vowel : ",c)

for i in range(len(content)):
    for j in range(i):
      if (len(content[j])<len(content[j+1])):
        content[j],content[j+1]=content[j+1],content[j]
print("The longest name in the file is : ",content[0])

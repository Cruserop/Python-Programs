print("Enter a word")
x=input()
x=x.lower()
for char in sorted(set(x)):
    if char.isalpha():
        print(x.count(char),char)
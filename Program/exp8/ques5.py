print("-----EXP-5-----")
try:
    x=input("Enter the name of the file : ")
    with open(f"{x}.txt","w") as file:
        # y=file.readlines()
        file.write("hello")
except FileNotFoundError:
    print("The file was not found")
except PermissionError:
    print("You don't have the permission")
else:
    print("The file was found")
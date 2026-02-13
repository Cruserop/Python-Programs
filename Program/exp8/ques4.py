print("-----EXP-4-----")
n=int(input("Enter the number of cases : "))
for i in range(n):
    try:
       a,b=map(int,input("Enter the values separated by space : ").split())
       result=a//b
    except ZeroDivisionError:
        print("Cannot divide by zero")
    except ValueError:
        print("invalid literal for int() with base 10:")
    else:
        print("The result is : ",result)
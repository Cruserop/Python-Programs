n=int(input("enter number of values:"))
v=tuple(float(input(f"enter value{i+1}:"))for i in range(n))
average=sum(v)/len(v)
print(average)
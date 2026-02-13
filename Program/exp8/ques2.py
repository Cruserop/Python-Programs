print("-----EXP-2-----")
with open("Numbers.txt","r") as file:
    num=[int(line.strip()) for line in file]
    print("Maximum number in the file is : ",max(num))
    count=0
    s=0
    u=len(num)
    for i in range(u):
        s=s+num[i]
    avg=s/u
    print("Average of the numbers in the file is : ",avg)
    for i in range(u):
        if(num[i]>100):
            count=count+1
print("The number of values lager the 100 is : ",count)

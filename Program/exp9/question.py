#Experiment 1
class Student:
    pass

n = input("Enter name : ")
sap = int(input("Enter SAP ID : "))
marks = []
for i in range(3):
    m = int(input(f"Enter marks in subject {i+1} : "))
    marks.append(m)
    
Hrishabh = Student()
Hrishabh.name = n
Hrishabh.sap_id = sap
Hrishabh.marks = marks
print("Name :", Hrishabh.name, "\nSAP ID : ", Hrishabh.sap_id, "\nMarks : ", Hrishabh.marks)


#Experiment 2
class Student:
    def __init__(self, name, sap_id, marks):
        self.name = name
        self.sap_id = sap_id
        self.marks = marks

    def percentage(self):
        total = 0
        for i in self.marks:
            total += i
        total /= 3
        return total

    def display_result(self):
        if self.percentage() > 40:
            return "Pass"
        else:
            return "Fail"

    def display_average(self):
        return self.percentage() / 100
            

print("a.)")
n = input("Enter name : ")
sap = int(input("Enter SAP ID : "))
marks = []
for i in range(3):
    m = int(input(f"Enter marks in subject {i+1} : "))
    marks.append(m)

Hrishabh = Student(n, sap, marks)
print("Name :", Hrishabh.name, "\nSAP ID : ", Hrishabh.sap_id, "\nMarks : ", Hrishabh.marks)

print("b.)")
print(Hrishabh.percentage())

print("c.)")
print(Hrishabh.display_result())

print("d.)")
print(Hrishabh.display_average())


#Experiment 3
class Grandfather():
    def speak(self):
        return "Radhe Radhe"
    
class Father(Grandfather):
    def greet(self):
        return "Hello"

class Mother():
    def welcome(self):
        return "Namaste"

class Step_child(Father):
    def skibidi(self):
        return "Skibidi"
    
class Child(Father, Mother):
    def whassup(self):
        return "Whassup"

f = Father()
print(f.speak())
print(f.greet())

child = Child()
print(child.greet())
print(child.welcome())
print(child.whassup())
print(child.speak())

sc = Step_child()
print(sc.greet())
print(sc.skibidi())


#Experiment 4
class Person1:
    def speak(self):
        return "Kya haal hai?"

class Person2(Person1):
    def speak(self):
        return "Badhiya haal hai"
class Person3(Person1):
    def speak(self):
        return super().speak() + " Sab badhiya?"

p1 = Person1()
p2 = Person2()
p3 = Person3()
print(p1.speak())
print(p2.speak())
print(p3.speak())

#Experiment 5
class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __add__(self, other):
        return Point(self.x + other.x, self.y + other.y)

P1 = Point(10, 20)
P2 = Point(12, 15)
P3 = P1 + P2
print(P3.x, P3.y)

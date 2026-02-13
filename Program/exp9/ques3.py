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

class Student:
    def __init__(self, name, sap_id, marks):
        self.name = name
        self.sap_id = sap_id
        self.marks = marks

    def percentage(self):
        total = 0
        for i in self.marks:
            total+=i
        total /= 3
        return total

    def display_result(self):
        if(self.percentage() > 40):
            return "Pass"
        else:
            return "Fail"

    def display_average(self):
        return self.percentage() / 100
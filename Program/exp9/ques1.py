class Student:
    def __init__(self, name, sap_id, marks):
        self.name = name
        self.sap_id = sap_id
        self.marks = marks  

    def display(self):
        print(f"Name: {self.name}, SAP ID: {self.sap_id}, Marks: {self.marks}")

    def marks_percentage(self):
        return sum(self.marks) / 3

    def display_result(self):
        if all(mark > 40 for mark in self.marks):
            return "Pass"
        else:
            return "Fail"


def class_average(students):
    total_percentage = sum(student.marks_percentage() for student in students)
    return total_percentage / len(students)


students = []
for i in range(3):
    name = input(f"Enter name of student {i+1}: ")
    sap_id = input(f"Enter SAP ID of student {i+1}: ")
    phy = int(input("Enter Physics marks: "))
    chem = int(input("Enter Chemistry marks: "))
    maths = int(input("Enter Maths marks: "))
    students.append(Student(name, sap_id, [phy, chem, maths]))


for student in students:
    student.display()
    print(f"Percentage: {student.marks_percentage():.2f}")
    print(f"Result: {student.display_result()}")
    print("-" * 30)

print(f"Class Average Percentage: {class_average(students):.2f}")

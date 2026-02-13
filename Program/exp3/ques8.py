name = "Hrishabh Tamta"
roll_no = "R17234512"
sapid = "590016579"
sem = 1
course = "B.Tech. CSE"
a=int(input("Enter marks of python : \n"))
b=int(input("Enter marks of PDS : \n"))
c=int(input("Enter marks of Chemistry : \n"))
d=int(input("Enter marks of Physics : \n"))
e=int(input("Enter marks of English : \n"))
total_marks = a+b+c+d+e
max_marks = 500
percentage = (total_marks / max_marks) * 100
cgpa = percentage / 10
if 0 <= cgpa <= 3.4:
    grade = "F"
elif 3.5 <= cgpa <= 5.0:
    grade = "C+"
elif 5.1 <= cgpa <= 6.0:
    grade = "B"
elif 6.1 <= cgpa <= 7.0:
    grade = "B+"
elif 7.1 <= cgpa <= 8.0:
    grade = "A"
elif 8.1 <= cgpa <= 9.0:
    grade = "A+ (Excellent)"
elif 9.1 <= cgpa <= 10.0:
    grade = "O (Outstanding)"
print("Grade Sheet")
print(f"Name: {name}")
print(f"Roll Nu\0pn8nmber: {roll_no}")
print(f"SAP ID: {sapid}")
print(f"Sem: {sem}")
print(f"Course: {course}")
print(f"PDS: {b}")
print(f"Python: {a}")
print(f"Chemistry: {c}")
print(f"English: {e}")
print(f"Physics: {d}")
print("percentage:",percentage)
print("cgpa:",cgpa)
print("Grade:", grade)
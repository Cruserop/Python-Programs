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
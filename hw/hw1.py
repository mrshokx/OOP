class Student:
    def __init__(self, id, first_name, last_name):
        self.id=id
        self.first_name=first_name
        self.last_name=last_name
        self.grades=[]
    def get_full_name(self):
        return f"{self.first_name} {self.last_name}"
    def add_grade(self, grade):
        self.grades.append(grade)
    def get_average(self):
        return sum(self.grades)/len(self.grades)
    def __str__(self):
        return f"""Talaba IDsi: {self.id}
Talaba ismi: {self.first_name}
Talaba familiyasi: {self.last_name}
Talabani ortacha baxosi: {self.get_average()}"""

talaba = Student(id=1, first_name="Ali", last_name="Karimov")
talaba.add_grade(90)
talaba.add_grade(80)
talaba.get_average()
print(talaba)
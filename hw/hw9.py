class Course:
    def __init__(self, id, name, instructor):
        self.id = id
        self.name = name
        self.instructor = instructor
        self.students = []        

    def add_student(self, student_id, first_name, last_name):
        self.students.append((student_id, first_name, last_name))

    def remove_student(self, student_id):
        for student in self.students:
            if student[0] == student_id:
                self.students.remove(student)
                return
        print("Bunday talaba topilmadi")

    def get_student_count(self):
        return len(self.students)

    def __str__(self):
        return (f"Kurs: {self.name} | O'qituvchi: {self.instructor} | "
                f"Talabalar soni: {self.get_student_count()}")


kurs = Course(id=101, name="Python", instructor="Olimov Rustam")

kurs.add_student(1, "Ali", "Karimov")
kurs.add_student(2, "Vali", "Usmonov")

print(kurs.get_student_count())   

kurs.remove_student(1)

print(kurs)
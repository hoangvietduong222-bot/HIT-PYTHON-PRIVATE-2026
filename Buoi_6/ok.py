class User:
    def __init__(self, name):
        self.name = name

class Student(User):
    def __init__(self, name, student_id):
        super().__init__(name)
        self.student_id = student_id

s = Student("Lan", "SV01")
print(s.name, s.student_id)
# Lan SV01

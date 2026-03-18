class Student:
    def __init__(self, name, student_id, mob):
        self.name = name
        self.student_id = student_id
        self.mob = mob

    def play(self):
        print("can paly on thr grd")
    def study(self):
        print("can study")
    def issue_book(self):
        print("can issue")    
name = input("Enter student name: ")
student_id = int(input("Enter student ID: "))
mob = int(input("Enter mobile number: "))
data = Student(name, student_id, mob)
print(data.name)
print(data.student_id)
print(data.mob)
data.play()
data.study()
data.issue_book()
print(data)
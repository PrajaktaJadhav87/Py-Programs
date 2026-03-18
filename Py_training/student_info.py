class Student:
    def __init__(self):
        self.name = ""
        self.mo = ""
        self.marks = ""

    def putdata(self):
        self.name = input("Enter Name: ")
        self.mo = input("Enter Roll No: ")
        self.marks = input("Enter Marks: ")

    def display(self):
        print("Name:", self.name)
        print("Roll No:", self.mo)
        print("Marks:", self.marks)


student_list = []

def add_student():
    s = Student()
    s.putdata()
    student_list.append(s)

def display_student():
    for i, student in enumerate(student_list, start=1):
        print("Student", i, ":")
        student.display()

while True:
    print("1. Add Student")
    print("2. Display Student")
    print("3. Exit")
    choice = input("Enter choice: ")

    if choice == "1":
        add_student()
    elif choice == "2":
        display_student()
    elif choice == "3":
        break
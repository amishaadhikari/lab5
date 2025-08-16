class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks
    def show_details(self):
        print(f"Name: {self.name}, Marks: {self.marks}")

student1 = Student("Aaa", 90.75)
student2 = Student("Bbb", 60)
student3 = Student("Ccc", 95)

student1.show_details()
student2.show_details()
student3.show_details()

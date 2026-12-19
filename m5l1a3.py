class students:
    grade = 7
    roll_no = 10
    def __init__(self, name, age):
        self.name = name
        self.age = age
student1 = students("Alice", 20)

student2 = students("Bob", 22)
print("student1 name is:", student1.name)
print("student1 grade is :", student1.grade)
print("student1 age is : ", student1.age)
print("student1 roll number is :", student1.roll_no)

print()

print("student2 name is :", student2.name)
print("student2 grade is :", student2.grade)
print("student2 age is :", student2.age)
print("student2 roll number is :", student2.roll_no)

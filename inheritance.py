class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def greet_user(self):
        print(f"Hello, my name is {self.name}!")
class Teacher(Person):   #inherit person class
    def __init__(self, name, subject, age):
        super().__init__(name, age)
        self.subject = subject

    def teach(self):
        print(f"I am {self.subject}, my name is {self.name}!")
class Student(Person):

    def __init__(self, name, grade):
        super().__init__(name, grade)
        self.grade = grade

    def study(self):
        print(f"{self.name} is studying {self.grade}")

t1=Teacher(name="Erick", subject="Python Programming", age=28)
t1.teach()

s1=Student(name="Eliud", grade="10")
s1.study()
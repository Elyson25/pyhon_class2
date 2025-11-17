# define a class
# is a blueprint of an object

class Student(object):
    #DEFINE A CONSTRUCTOR
    def __init__(self,name,score):
        self.name=name
        self.score=score

    #define a method
    def display(self):
        print(f"{self.name} score is {self.score}")

    #define a method to check if student passes
    def check_pass(self):
        return self.score>=50

    #create objects
s1 = Student(name="Maxwell",score=80)
s2 = Student(name="Eddy",score=70)
s3 = Student(name="Anitah",score=90)

    # use method
s1.display()
print(f"passed status: {s1.check_pass()}s")

s2.display()
print(f"passed status: {s2.check_pass()}s")

s3.display()
print(f"passed status: {s3.check_pass()}s")


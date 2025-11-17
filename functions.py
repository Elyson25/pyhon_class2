def myfunction():
    print("This is my first function")
    myfunction()

#functions with parameters
def students(name,age, gender):
    print(f"student name is {name} ")
    print(f"student age is {age} ")
    print(f"student gender is {gender} ")
students("Eliud", 23, "M")
students("Kelly", 22, "M")

#function with return values
def add_numbers(a, b):
    return a + b
print(add_numbers(1, 2))

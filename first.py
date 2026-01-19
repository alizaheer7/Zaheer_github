print("Hello and welcome to basics of python programming")
class Person:
    def __init__(self, name, dept):
        self.name = name
        self.dept = dept
    def get_details(self):
        return f"Name: {self.name}: Department: {self.dept}"

p1 = Person ("Zaheer", "CSE")

a= (p1.get_details())
print(a)

p2=Person ("Name1", "Department1")
print(p2.get_details())
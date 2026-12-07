class Person:
    def __init__(self, first, last,):
        self.first = first
        self.last = last

    def get_info(self):
        return self.first + self.last

class Student(Person):
    def __init__(self,first,last,degree):
        Person().__init__(self,first,last)
        self.degree = degree
    def get_info(self):
        return Person.get_info(self) + ", degree: " + self.degree
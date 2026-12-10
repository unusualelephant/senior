class Product:
    def __init__ (self,name="",price=0.0):
        self.name = name
        self.price = price

    def getInfo(self):
        return f"{self.name} price at ${self.price:.2f}"


class Book(Product):
    def __init__ (self,name="",price = 0.0, author = ""):
        Product.__init__(self,name,price)
        self.author = author

    def getInfo(self):
        return f"{Product.getInfo(self)} written by {self.author}"
    
    # movie class that inherits product, add year attribute that is an integer
    # override the getInfo but return year in () - (2026) at the end

class Movie(Product):
    def __init__ (self,name="",price = 0.0,year = 0.0):
        Product.__init__(self,name,price)
        self.year = year

    def getInfo(self):
        return f"{Product.getInfo(self)}({str(self.year)})"
    
    
p1 = Product()
p1.name = "Computer"
p1.price = 899.75
print(p1.getInfo())

p2 = Product("Chair",275)
print(p2.getInfo())

b1 = Book("My Book",24.95,"Anyone")
print(b1.getInfo())

m1 = Movie("Elf",10,2003)
print(m1.getInfo())
p1 = b1
print(p1.getInfo())
b1 = p2
print(b1.getInfo())
print(p1.author)

if isinstance(m1,Movie):

    print("It is a movie")
else:
    print("It is not a movie")




"""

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

"""
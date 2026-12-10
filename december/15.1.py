class Animal:
    def __init__ (self,name="",age=0):
        self.name = name
        self.age = age
    def getInfo(self):
        return f"{self.name} is {self.age} years old!"

class Dog(Animal):
    def __init__ (self,name="",age=0,breed=""):
        Animal.__init__(self,name,age)
        self.breed = breed
    def getInfo(self):
        return f"{self.name} is a {self.age} year-old {self.breed}!"

class Cat(Animal):
    def __init__ (self,name="",age=0,catType=""):
        Animal.__init__(self,name,age)
        self.catType = catType
    def getInfo(self):
        return f"{self.name} is a {self.age} year-old {self.catType} cat!"


a = Cat(Animal())
a.name = input("Name:")
a.age = input("Age:")
x = input("Dog or Cat?").lower()

if x == "dog":
    a.breed = input("Breed:")
else:
    a.catType = input("Type of cat? (domestic, wild):")

print(a.getInfo())

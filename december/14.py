class Receipt:
    def __init__(self,name,item,quantity,price):
        self.name = str(name)
        self.item = str(item)
        self.quantity = int(quantity)
        self.price = float(price)
    def calc_total(self):
        total = self.quantity * self.price
        return total
    def info(self):
        return self.name + " purchased " + str(self.quantity) + " " + self.item + "(s) for a total of $" + str(self.calc_total())

receipt = Receipt("Barbie","brush",5,0.99)
print(receipt.info())

receipt2 = Receipt("Toni Morrison","pen",15,0.75)
print(receipt2.info())

"""
class Student:
    def __init__(self,id,name,score):
        self.id = str(id)
        self.name = str(name)
        self.score = int(score)
        if self.score >= 90:
            self.grade = "A"
        elif self.score >= 80:
            self.grade = "B"
        elif self.score >= 70:
            self.grade = "C"
        elif self.score >= 60:
            self.grade = "D"
        else:
            self.grade = "F"
    def info(self):
            return self.name + " earned the letter grade of " + self.grade

student = Student("A100","Sue Smith",82)
print(student.info())
"""

"""
class Animal:
    def __init__(self,species,name,age):
        self.species = str(species)
        self.name = str(name)
        self.age = int(age)
    def get(self):
        return self.name + " is a " + str(self.age) + " year old " + self.species
    def more_info(self):
        if self.age > 3:
            # old
            return "Name:" + self.name + "| Species:" + self.species + "| Age:" + str(self.age) + ("(adult)")
        else:
            # young
            return "Name: " + self.name + " | Species: " + self.species + " | Age: " + str(self.age) + ("(young)")

animal = Animal("Cat","Coco",2)
print(animal.get())

animal2 = Animal("Cat","Coco",2)
print(animal2.more_info())

animal3 = Animal("Dog","Freja",8)
print(animal3.more_info())
"""



"""
class Rectangle:
    def __init__(self, length, width):
        self.length = length
        self.width = width
    def calc_area(self):
        return "Area: " +  str(self.length * self.width)
    def calc_perimeter(self):
        return  "Perimeter: " + str(2 * (self.length + self.width))

rect = Rectangle(5,3)
print(rect.calc_area())
print(rect.calc_perimeter())

rect2 = Rectangle(10,5)
print(rect2.calc_area())
print(rect2.calc_perimeter())
"""
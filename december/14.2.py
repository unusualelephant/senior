class Trip:
    def __init__(self, destin, distance, gascost, mileage):
        self.destin = destin
        self.distance = float(distance)
        self.gascost = float(gascost)
        self.mileage = float(mileage)
    def getInfo(self):
        return "The trip to " + self.destin + " is " + str(self.distance) + " miles, costs $" + str(self.gascost) + " in gas, and gets " + str(self.mileage) + " miles per gallon."

trip = Trip("Panama", 300, 50, 25)
print(trip.getInfo())

trip2 = Trip("Alaska", 500, 100, 30)
print(trip2.getInfo())





"""

# assignment

class Employee:
    def __init__(self, number, name, department, msalary):
        self.number = number
        self.name = name
        self.department = department
        self.msalary = float(msalary)
    def getInfo(self):
        return "Employee #" +self.number + " is named " + self.name + ", works in the " + self.department + " department, and earns $" + str(self.msalary) + " monthly."

em = Employee("S123", "Michael Wilson", "Accounting", 5000)
print(em.getInfo())

em2 = Employee("S444", "Kim McMillion", "IT", 7500)
print(em2.getInfo())


"""

"""

class Dog:
    def __init__(self,breed,name):
        self.breed = breed
        self.name = name

    def getInfo(self):
        return self.breed + ""+ self.name

"""


"""
class Person:
    def __init__(self,name,last): 
        self.firstname = first
        self.lastname = last
"""

"""
class Circle:
    def __init__(self,radius): #required
        self.radius = radius

c1 = Circle(10)
print(c1.radius)
c1.radius = 25
print(c1.radius)
print(c2.radius)
c3 = Circle(27)
print(c3.radius)
"""
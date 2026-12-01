class Song:
    def __init__(self):
        self.title = ""
        self.genre = ""
    def get_info(self):
        return self.title + ", " + self.genre

songa = Song()
songa.title = "Waltz of the Flowers by Tchaikovsky"
songa.genre = "orchestral waltz"
print(songa.get_info())

songb = Song()
songb.title = "Lonely Day by System of a Down"
songb.genre = "Nu Metal"
print(songb.get_info())



"""

class Student:
    def __init__(self):
        self.id = ""
        self.name = ""
        self.age = 0
    def get_info(self): #empty method
            return self.id + " " + self.name + " " + str(self.age)

studenta = Student()
studenta.id = "A123"
studenta.name = "Anthony Jones"
studenta.age = 16
print(studenta.get_info())

studentb = Student()
studentb.id = "B123"
studentb.name = "Remi Schrader"
studentb.age = 17
print(studentb.get_info())


"""

    








"""

class Car:
    def __init__(self): #empty constructor
        self.year = 0
        self.make = ""
        self.model = ""
    def get_info(self): #empty method
        return str(self.year) + " " + self.make + " " + self.model

carl = Car() #create instance of car class
carl.year = 2024
carl.make = "Mazda"
carl.model = "CX-5"
print(carl.get_info())

cara = Car()
cara.year = 2027
cara.make = "Ford"
cara.model = "Mustang"
print(cara.get_info())


"""


"""

print(carl.year) #gettomg what is in year attribute, read
print(carl.make)

carl.year = 2022
print(carl.year, carl.make, carl.model)

"""
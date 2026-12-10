class Rectangle:

    def __init__(self, height, width):
        self.height = height
        self.width = width

    def calc_area(self):
        return str(self.height * self.width)
    
    def calc_perimeter(self):
        return str(2 * (self.height + self.width))
    
    def info(self):
        return "Length:    " + str(self.height) + "\nWidth:     " + str(self.width) + " \nPerimeter: " + self.calc_perimeter() + " \nArea:      " + self.calc_area() + "\n"

    def stars(self):
        for x in range(self.width):
            print("*", end=" ")

        for y in range(self.height - 1):
            print("*", end=" ")

            for z in range(self.width - 1):
                print(" ", end=" ")
            print("*")

        for x in range(self.width + 1):
            print("*", end=" ")
        return ""

class Square(Rectangle):
    def __init__(self, height, width,length):
        Rectangle.__init__(self,height,width)
        self.length = length
    def getInfo(self):
        


        
while True:

    x = input("Rectangle or square? (r/s):").lower()
    if x == "r":
        height = int(input("Height: "))
        width = int(input("Width: "))

        rectangle = Rectangle()
        print(rectangle.info())

        print(rectangle.stars())
    if x == "s":
        length = int(input("Length: "))

        square = Square(Rectangle(height,width,length))
        print(square(rectangle.info()))
        print(square(rectangle.stars()))

    choice = input("\nContinue? (y/n): ")

    if choice.lower() != "y":
        break


print("Goodbye!")
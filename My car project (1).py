class Car:
    def __init__(self, brand, color):
        self.brand = brand
        self.color = color

    def drive(self):
        print(self.brand, "is driving")

my_car = Car("Toyota", "Matte Black")
my_car.drive()
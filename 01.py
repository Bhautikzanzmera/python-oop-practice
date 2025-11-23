# Basic of making class and object

# class Car:
#    brand = None
#    model = None

# make object
# my_car = Car()
# print(my_car)


class Car:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model

# make object
my_car = Car("Toyota", "Corolla")
print(my_car.brand)
print(my_car.model)

my_new_car = Car("Tata", "Safari")
print(my_new_car.model)

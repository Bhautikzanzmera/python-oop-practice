# Inheritance

class Car:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model

    # new function
    def full_name(self):
        return f"{self.brand} {self.model}" # formated string

# New class for electric car with inheritate all properties from class Car
class ElectricCar(Car):
    def __init__(self, brand, model, bettery_size):
        super().__init__(brand, model) # take all things from super class Car
        self.bettery_size = bettery_size # because it is new attribute, not in super class

my_tesla = ElectricCar("Tesla", "Model S", "85kWH")
print(my_tesla.model)
print(my_tesla.full_name())

# make object
'''my_car = Car("Toyota", "Corolla")
print(my_car.brand)
print(my_car.model)
print(my_car.full_name()) # () -> because full name is not variable, it is a function

my_new_car = Car("Tata", "Safari")
print(my_new_car.model)'''
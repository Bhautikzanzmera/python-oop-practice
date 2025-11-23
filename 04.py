# Incapsulation
# Modify the Car class to encapsulate the brand attribute, making it privet, and provide a getter method for it

class Car:
    def __init__(self, brand, model):
        self.__brand = brand # __ means privet attribute
        self.model = model

    # make getter nethod to access private attribute
    def get_brand(self):
        return self.__brand + "!!"
    
    # new function
    def full_name(self):
        return f"{self.__brand} {self.model}" # formated string

# New class for electric car with inheritate all properties from class Car
class ElectricCar(Car):
    def __init__(self, brand, model, bettery_size):
        super().__init__(brand, model) # take all things from super class Car
        self.bettery_size = bettery_size # because it is new attribute, not in super class

my_tesla = ElectricCar("Tesla", "Model S", "85kWH")
# print(my_tesla.__brand) # will give error
print(my_tesla.get_brand())
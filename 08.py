# Property Decoraters // little tricky
# Use property decorater in the Car class to make the model attribute read only
# We will make model: Read only

class Car:
    total_car = 0

    def __init__(self, brand, model):
        self.__brand = brand # __ means privet attribute
        self.__model = model # we can change model
        Car.total_car += 1

    # make getter nethod to access private attribute
    def get_brand(self):
        return self.__brand + "!!"
    
    # new function
    def full_name(self):
        return f"{self.__brand} {self.__model}" # formated string
    
    # fuel types
    def fuel_type(self):
        return "Petrol or Diesel"
    
    # static method
    @staticmethod # decorater
    def general_description(): # no need of self, as object don't need to connect
        return "Cars are means of transport"

    @property
    def model(self):
        return self.__model

# New class for electric car with inheritate all properties from class Car
class ElectricCar(Car):
    def __init__(self, brand, model, bettery_size):
        super().__init__(brand, model) # take all things from super class Car
        self.bettery_size = bettery_size # because it is new attribute, not in super class
    
    def fuel_type(self):
        return "Electric charge"
    
my_tesla = ElectricCar("Tesla", "Model S", "85kWH")
# print(my_tesla.fuel_type())

safari = Car("Tata", "Safari")
# safari.model = "Nexon"
print(safari.model)
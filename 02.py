# Add functionality in code: user want brand name and model name in one line

class Car:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model

    # new function
    def full_name(self):
        return f"{self.brand} {self.model}" # formated string

# make object
my_car = Car("Toyota", "Corolla")
print(my_car.brand)
print(my_car.model)
print(my_car.full_name()) # () -> because full name is not variable, it is a function

my_new_car = Car("Tata", "Safari")
print(my_new_car.model)
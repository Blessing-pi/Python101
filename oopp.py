class Car:

    wheel = 4

    def __init__(self, make, model, year):

        self.make = make
        self.model = model
        self.year = year
        self.brand = "toyota"
        
    def drive(self):
        self.brand = "legxuz"
        print(f"{self.make} of {self.model} of year {self.year} that have {self.wheel} tire, is driving personal brand made by {self.brand} ")

car1 = Car("Toyota", "camry", 2007)
car1.drive()

#first 
class CocaCola :

    secret_formula = "7 grams of sugar"

    def __init__(self, drink_name, size, price):
        self.drink_name = drink_name
        self.size = size
        self.price = price
        self.sold = 0

    def sell(self):
        self.sold += 1
        print(f"Serving {self.drink_name}({self.size}). Total sold{self.sold}")

        drink1 = CocaCola("CocaCola", "500ml", 200)
        drink2 = CocaCola("CocaCola", "350ml", 150)
        print("Secret formula:", CocaCola.secret_formula)

        drink1.sell()
        drink2.sell()


        
from abc import ABC, abstractmethod
class CoffeeMachine(ABC):

    @abstractmethod
    def make_coffee(self):
        pass
class Ingredients:
    def __init__(self):
        self.__coffee_beans = "Coffee Beans"
        self.__milk = "Milk"
        self.__hot_water = "Hot Water"
        self.__matcha = "Matcha Flavor"
    def get_coffee_beans(self):
        return self.__coffee_beans

    def get_milk(self):
        return self.__milk

    def get_hot_water(self):
        return self.__hot_water

    def get_matcha(self):
        return self.__matcha


ingredients = Ingredients()
class Espresso(CoffeeMachine):

    def make_coffee(self):
        print("\nMaking Espresso...")
        print(f"Using: {ingredients.get_coffee_beans()} + "
              f"{ingredients.get_hot_water()}")
class Americano(Espresso):
    def make_coffee(self):
        print("\nMaking Americano...")
        print(f"Using: {ingredients.get_coffee_beans()} + "
              f"Extra {ingredients.get_hot_water()}")
class Latte(Americano):
    def make_coffee(self):
        print("\nMaking Latte...")
        print(f"Using: {ingredients.get_coffee_beans()} + "
              f"{ingredients.get_milk()} + "
              f"{ingredients.get_hot_water()}")
class Cappuccino(Latte):
    def make_coffee(self):
        print("\nMaking Cappuccino...")
        print(f"Using: Strong Espresso + Foamed "
              f"{ingredients.get_milk()}")
class Mocha(Latte):
    def make_coffee(self):
        print("\nMaking Mocha...")
        print(f"Using: Espresso + Chocolate + "
              f"{ingredients.get_milk()}")
class Matcha(CoffeeMachine):

    def make_coffee(self):
        print("\nMaking Matcha...")
        print(f"Using: {ingredients.get_matcha()} + "
              f"{ingredients.get_hot_water()} + "
              f"{ingredients.get_milk()}")
class GreenTea(CoffeeMachine):

    def make_coffee(self):
        print("\nMaking Green Tea...")
        print(f"Using: Green Tea Leaves + "
              f"{ingredients.get_hot_water()}")
drinks = [
    Espresso(),
    Americano(),
    Latte(),
    Cappuccino(),
    Mocha(),
    Matcha(),
    GreenTea()
]

for drink in drinks:
    drink.make_coffee()
class Recipe:
    def make_recipe(self, coffee="Espresso",
                    milk=False,
                    water=True,
                    matcha=False):

        print(f"\nRecipe for {coffee}")

        if water:
            print("- Add Hot Water")

        if milk:
            print("- Add Milk")

        if matcha:
            print("- Add Matcha Flavor")

        print("- Brew Completed")
r1 = Recipe()
r1.make_recipe()

r2 = Recipe()
r2.make_recipe(coffee="Latte", milk=True)

r3 = Recipe()
r3.make_recipe(coffee="Matcha",
               milk=True,
               matcha=True)
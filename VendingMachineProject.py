class Beverage:
    def __init__(self, name, price):
        self.name = name
        self.price = price


class VendingMachine:
    def __init__(self):
        self.items = {
            "1": Beverage("Mountain Dew Voltage Blue", 2.00),
            "2": Beverage("Strawberry Fanta", 2.00),
            "3": Beverage("Coke", 1.25),
            "4": Beverage("Sprite", 1.25),
            "5": Beverage("Grape Fanta", 1.50),
            "6": Beverage("Dr Pepper", 2.00)
        }

    def show_menu(self):
        print("===== Danny's Vending Machine =====")
        for key in self.items:
            drink = self.items[key]
            print(key + ".", drink.name, "- $", drink.price)

    def run(self):
        while True:
            self.show_menu()
            choice = input("Choose a Drink (1-6): ")

            if choice not in self.items:
                print("Invalid choice. Try again.\n")
                continue

            drink = self.items[choice]
            print("You chose:", drink.name)
            print("Price: $", drink.price)

            inserted = 0.0

            while inserted < drink.price:
                try:
                    money = float(input("Insert money: "))
                    inserted += money
                except:
                    print("Please enter a number.")
                    continue

                if inserted < drink.price:
                    print("Not enough money. You still need $", round(drink.price - inserted, 2))

            if inserted > drink.price:
                change = round(inserted - drink.price, 2)
                print("Vending", drink.name)
                print("Returning change: $", change)
            else:
                print("Vending", drink.name)

            print("Thank you!\n")


machine = VendingMachine()
machine.run()

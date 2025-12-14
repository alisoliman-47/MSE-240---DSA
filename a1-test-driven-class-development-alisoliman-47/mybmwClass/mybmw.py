# mybmw.py
# Assignment 1
# Written; Oct. 1, 2025
# Author: Ali Soliman
# Email: aasolima@uwaterloo.ca
# Student ID: 20951172
# Input: Methods accept typed parameters (e.g., body style, colour, add-on selection, mileage, discounts, and price actions) and raise TypeError/ValueError on invalid values.
# Output: Accessors return the current state (name, price, stock, kms, colour, lists) or booleans (e.g., find_stock), while mutators return None and update the object in place.
# Source code for the mybmw class. An implementation of an online store for BMW cars. Specifically BMW M3 Competition.

class mybmw: 
    """ mybmw:

    This is a class that implements a online store allowing a user to purchase BMW cars.
    """

    def __init__(self, style : str, colour : str):
        """mybmw constructor

        style: the style of the desired bmw car
        colour: the colour of the desired bmw car
        """
        self._name = "2021 BMW M3 Competition"

        car_body = ["sedan", "coupe", "suv", "convertible"]

        if style in car_body:
            self._body = style

        elif type(style) != str:
            raise TypeError("Body style must be a string")
        elif style not in car_body:
            raise ValueError("Body style not available")

        self.state = "new"
        self._price = 80000.0
        self._inventory = 100
        self._stock = True
        self._kms = 0.0
        self._colourOptions = ["black", "white", "red", "orange", "pink", "blue", "purple", "pink"]

        if colour in self._colourOptions:
            self._colour = colour
        elif type(colour) != str:
            raise TypeError("Colour must be a string")
        else:
            raise ValueError("Colour not available")

        self._addOnsPrices = [5500.0, 2500.0, 1800.0, 900.0, 700.0, 3200.0, 3800.0, 1500.0, 1200.0, 2200.0]
        self._addOns = [
            "M Performance Package",
            "Upgraded Rims",
            "Massage Seats",
            "Sports Steering Wheel",
            "Upgraded Interior Lighting",
            "M Exterior Package",
            "Carbon Fiber Package",
            "Laser Headlights",
            "Harman Kardon Audio",
            "Driver Assistance Pro",
        ]
        self._addOnsSelected = []
## Accessors

    def get_name(self) -> str:
        """get_name()

        Returns the class's name.
        """
        return self._name
    

    def get_body(self) -> str:
        """get_body()

        Returns the class's body.
        """
        return self._body

    def get_price(self) -> float:
        """get_price()

        Returns the SampleClass's price.
        """
        return self._price

    def get_inventory(self) -> int:
        """get_inventory()

        Returns the class's inventory number.
        """
        return self._inventory

    def find_stock(self) -> bool:
        """find_stock()

        Returns whether the class is in stock.
        """
        return self._stock

    def get_usage(self) -> str:
        """get_usage()

        Returns the class's usage state.
        """
        return self._state

    def get_kms(self) -> float:
        """get_kms()

        Returns the class's kilometers.
        """
        return self._kms

    def get_colour(self) -> str:
        """get_colour()

        Returns the class's colour.
        """
        return self._colour

    def get_add_ons(self) -> list[str]:
        """get_add_ons()

        Returns the class's add ons.
        """
        return self._addOns

    def get_add_ons_prices(self) -> list[float]:
        """get_add_ons_prices()

        Returns the class's add on prices.
        """
        return self._addOnsPrices

    def get_add_ons_selected(self) -> list[str]:
        """get_add_ons_selected()

        Returns the class's add ons selected.
        """
        return self._addOnsSelected

    def get_colours_avail(self) -> list[str]:
        """get_colours_avail()

        Returns the class's available colours.
        """
        return self._colourOptions

## Mutators

    def edit_body(self, style:str):
        """edit_body()

        Changes the body style of the car
        """
        style = style.lower()
        car_body = ["sedan", "coupe", "suv", "convertible"]

        if style in car_body:
            self._body = style

        elif type(style) != str:
            raise TypeError("Body style must be a string")
        
        else:
            raise ValueError("Body style not available")

    def edit_price(self, cost:float, action: str):
        """edit_price()

        Changes the price of the car according to an agreement
        """
        if type(cost) != float:
            raise ValueError("Cost must be a float")
        if cost < 0:
            raise ValueError("Cost must be a positive float")
        if action != "+" and action != "-":
            raise ValueError("Action must be + or -")
        else:
                if action == "+":
                    self._price += cost
                elif action == "-":
                    self._price -= cost

    def update_price(self, discount:int):
        """update_price()

        Changes the price of the car according to a discount applied depending on the conditions of the car
        """
        if discount < 0 or type(discount) != int:
            raise ValueError("Discount must be a positive float")
        elif discount > 100:
            raise ValueError("Discount cannot be greater than 100%")
        else:
            self._price -= (self._price * (discount / 100))

    def update_stock(self, amount:int):
        """update_stock()

        Descrease the quantity of the car until it hits zero
        """
        if amount < 0:
            raise ValueError("Amount must be a positive integer")
        if self._inventory > 0:
            self._inventory -= amount
        if self._inventory == 0:
            self._stock = False

    def usage(self, state:str):
        """usage()

        Changes the condition of the car weather it is new or used
        """
        state = state.lower()
        if state == "new" or state == "used":
            self._state = state
        else:
            raise ValueError("State must be either new or used")

    def set_kms(self, mileage:float):
        """edit_kms()

        Changes the kms on the car
        """
        if type(mileage) != float or mileage < 0:
            raise ValueError("Mileage must be a positive float")
        self._kms = mileage

    def edit_colour(self, colour:str):
        """edit_colour()

        Changes the colour of the car
        """
        colour = colour.lower()
        if colour in self._colourOptions:
            self._colour = colour
        elif type(colour) != str:
            raise TypeError("Colour must be a string")
        else:
            raise ValueError("Colour not available")

    def edit_add_ons(self, upgrades: float):
        """edit_add_ons()

        Changes the add ons that the user selected
        """
        if upgrades in self._addOns:
            self._addOnsSelected.append(upgrades)
        elif type(upgrades) != str:
            raise TypeError("Add on must be a string")
        else:
            raise ValueError("Add on not available")


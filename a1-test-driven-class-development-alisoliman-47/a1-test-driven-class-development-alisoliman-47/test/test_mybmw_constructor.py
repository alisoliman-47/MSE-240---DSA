# test_mybmw_constructor.py
# Assignment 1
# Written; Oct. 1, 2025
# Author: Ali Soliman
# Email: aasolima@uwaterloo.ca
# Student ID: 20951172
# Input: Methods accept typed parameters (e.g., body style, colour, add-on selection, mileage, discounts, and price actions) and raise TypeError/ValueError on invalid values.
# Output: constructors return a new instance of the class or raise exceptions on invalid parameters.
# Description: This file contains the test cases for the constructor of the mybmw class.

import unittest
from test import mybmwBaseTestCase
from mybmwClass.mybmw import mybmw


class TestmybmwConstructor(mybmwBaseTestCase):


    #typical1 testing constructor. Ensures that the constructor creates an object with the correct default attributes.
    def test_constructor_typical1(self):
        car = self._mybmw_typical1
        self.assertIsNotNone(car)

        # defaults should match a fresh instance
        self.assertEqual(car.get_name(), "2021 BMW M3 Competition")
        self.assertEqual(car.get_body(), "sedan")
        self.assertEqual(car.state, "new")
        self.assertEqual(car.get_price(), 80000.0)
        self.assertEqual(car.get_inventory(), 100)
        self.assertTrue(car.find_stock()) 

        self.assertEqual(car.get_kms(), 0.0)
        self.assertEqual(car.get_colour(), "black")

        self.assertEqual(
            car.get_add_ons(),
            [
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
            ],
        )
        self.assertEqual(
            car.get_add_ons_prices(),
            [5500.0, 2500.0, 1800.0, 900.0, 700.0, 3200.0, 3800.0, 1500.0, 1200.0, 2200.0],
        )
        self.assertEqual(car.get_add_ons_selected(), [])
        self.assertEqual(
            car.get_colours_avail(),
            ["black", "white", "red", "orange", "pink", "blue", "purple", "pink"],
        )


    #Typical2 testing constructor. Ensures that the constructor creates an object with the correct default attributes.
    def test_constructor_typical2(self):
        sc = self._mybmw_typical2
        self.assertIsNotNone(sc)

        # defaults should match a fresh instance
        self.assertEqual(sc.get_name(), "2021 BMW M3 Competition")
        self.assertEqual(sc.get_body(), "coupe")
        self.assertEqual(sc.state, "new")
        self.assertEqual(sc.get_price(), 80000.0)
        self.assertEqual(sc.get_inventory(), 100)
        self.assertTrue(sc.find_stock())

        self.assertEqual(sc.get_kms(), 0.0)
        self.assertEqual(sc.get_colour(), "white")

        self.assertEqual(
            sc.get_add_ons(),
            [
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
            ],
        )
        self.assertEqual(
            sc.get_add_ons_prices(),
            [5500.0, 2500.0, 1800.0, 900.0, 700.0, 3200.0, 3800.0, 1500.0, 1200.0, 2200.0],
        )
        self.assertEqual(sc.get_add_ons_selected(), [])
        self.assertEqual(
            sc.get_colours_avail(),
            ["black", "white", "red", "orange", "pink", "blue", "purple", "pink"],
        )
    # Typical 1 attributes testing. Ensures that the attributes of the car are correct.
    def test_typical1_attributes(self):
        car = self._mybmw_typical1
        self.assertIn(car.get_body(), "sedan")
        self.assertIn(car.get_colour(), "black")

    # Typical 2 attributes testing. Ensures that the attributes of the car are correct.
    def test_typical2_attributes(self):
        car = self._mybmw_typical2
        self.assertIn(car.get_body(), "coupe")
        self.assertIn(car.get_colour(), "white")

    ## Errors

    # constructor type error testing, ensuring that the correct type of what we're looking for is present.
    def test_constructor_type(self):
        with self.assertRaises(TypeError):
            mybmw(123, "black")

        with self.assertRaises(TypeError):
            mybmw("sedan", 456)

    # constructor value error testing, ensuring that the correct value of what we're looking for is present.
    def test_constructor_value(self):
        with self.assertRaises(ValueError):
            mybmw("ant", "black")

        with self.assertRaises(ValueError):
            mybmw("sedan", "yellow")
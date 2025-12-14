# test_mybmw_accessors.py
# Assignment 1
# Written; Oct. 1, 2025
# Author: Ali Soliman
# Email: aasolima@uwaterloo.ca
# Student ID: 20951172
# Input: Methods accept typed parameters (e.g., body style, colour, add-on selection, mileage, discounts, and price actions) and raise TypeError/ValueError on invalid values.
# Output: Accessors return the current state (name, price, stock, kms, colour, lists) or booleans (e.g., find_stock), while mutators return None and update the object in place.
# This file contains the test cases for the accessors of the mybmw class.
# Description: The idea is that the test cases are independent of each other and given on the set typical cases.

import unittest
from test import mybmwBaseTestCase
from mybmwClass.mybmw import mybmw


class TestSampleClassAccessors(mybmwBaseTestCase):

    #Typical1 testing get_name. Ensures that the name of the car is correct.
    def test_getname_typical1(self):
        car = self._mybmw_typical1
        self.assertEqual(car.get_name(), "2021 BMW M3 Competition")


    #Typical1 testing get_price. Ensures that the price of the car is correct.
    def test_getprice_typical1(self):
        car = self._mybmw_typical1
        self.assertAlmostEqual(car.get_price(), 80000.0)


    #Typical1 testing get_body. Ensures that the body style of the car is correct.
    def test_getbody_typical1(self):
        car = self._mybmw_typical1
        self.assertEqual(car.get_body(), "sedan")

    #Typical1 testing get_colour. Ensures that the colour of the car is correct.
    def test_getcolour_typical1(self):
        car = self._mybmw_typical1
        self.assertEqual(car.get_colour(), "black")

    #Typical1 testing get_kms. Ensures that the kms of the car is correct.
    def test_getkms_typical1(self):
        car = self._mybmw_typical1
        self.assertAlmostEqual(car.get_kms(), 0.0)

    #Typical1 testing get_inventory. Ensures that the inventory of the car is correct.
    def test_getinventory_typical1(self):
        car = self._mybmw_typical1
        self.assertEqual(car.get_inventory(), 100)

    #Typical1 testing get_add_ons. Ensures that the add-ons of the car are correct.
    def test_getadd_ons_typical1(self):
        car = self._mybmw_typical1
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
    #Typical1 testing get_add_ons_prices. Ensures that the add-ons prices of the car are correct.
    def test_getadd_ons_prices_typical1(self):
        car = self._mybmw_typical1
        self.assertEqual(
            car.get_add_ons_prices(),
            [5500.0, 2500.0, 1800.0, 900.0, 700.0, 3200.0, 3800.0, 1500.0, 1200.0, 2200.0],
        )
    #Typical1 testing get_colours_avail. Ensures that the available colours of the car are correct.
    def test_getcolours_avail_typical1(self):
        car = self._mybmw_typical1
        self.assertEqual(
            car.get_colours_avail(),
            ["black", "white", "red", "orange", "pink", "blue", "purple", "pink"],
        )
    #Typical1 testing get_add_ons_selected. Ensures that the selected add-ons of the car are correct.
    def test_getadd_ons_selected_typical1(self):
        car = self._mybmw_typical1
        self.assertEqual(car.get_add_ons_selected(), [])

    #Typical1 testing find_stock. Ensures that the stock availability of the car is correct.
    def test_find_stock_typical1(self):
        car = self._mybmw_typical1
        self.assertTrue(car.find_stock())

    #Typical2 testing get_name. Ensures that the name of the car is correct.
    def test_getname_typical2(self):
        car = self._mybmw_typical2
        self.assertEqual(car.get_name(), "2021 BMW M3 Competition")

    #Typical2 testing get_price. Ensures that the price of the car is correct.
    def test_getprice_typical2(self):
        car = self._mybmw_typical2
        self.assertAlmostEqual(car.get_price(), 80000.0)

    #Typical2 testing get_body. Ensures that the body style of the car is correct.
    def test_getbody_typical2(self):
        car = self._mybmw_typical2
        self.assertEqual(car.get_body(), "coupe")

    #Typical2 testing get_colour. Ensures that the colour of the car is correct.
    def test_getcolour_typical2(self):
        car = self._mybmw_typical2
        self.assertEqual(car.get_colour(), "white")

    #Typical2 testing get_kms. Ensures that the kms of the car is correct.
    def test_getkms_typical2(self):
        car = self._mybmw_typical2
        self.assertAlmostEqual(car.get_kms(), 0.0)

    #Typical2 testing get_inventory. Ensures that the inventory of the car is correct.
    def test_getinventory_typical2(self):
        car = self._mybmw_typical2
        self.assertEqual(car.get_inventory(), 100)

    #Typical2 testing get_add_ons. Ensures that the add-ons of the car are correct.  
    def test_getadd_ons_typical2(self):
        car = self._mybmw_typical2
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

    #Typical2 testing get_add_ons_prices. Ensures that the add-ons prices of the car are correct.
    def test_getadd_ons_prices_typical2(self):
        car = self._mybmw_typical2
        self.assertEqual(
            car.get_add_ons_prices(),
            [5500.0, 2500.0, 1800.0, 900.0, 700.0, 3200.0, 3800.0, 1500.0, 1200.0, 2200.0],
        )

    #Typical2 testing get_colours_avail. Ensures that the available colours of the car are correct.
    def test_getcolours_avail_typical2(self):
        car = self._mybmw_typical2
        self.assertEqual(
            car.get_colours_avail(),
            ["black", "white", "red", "orange", "pink", "blue", "purple", "pink"],
        )

    #Typical2 testing get_add_ons_selected. Ensures that the selected add-ons of the car are correct.
    def test_getadd_ons_selected_typical2(self):
        car = self._mybmw_typical2
        self.assertEqual(car.get_add_ons_selected(), [])

    #Typical2 testing find_stock. Ensures that the stock availability of the car is correct.
    def test_find_stock_typical2(self):
        car = self._mybmw_typical2
        self.assertTrue(car.find_stock()) 
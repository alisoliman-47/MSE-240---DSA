# test_mybmw_mutators.py
# Assignment 1
# Written; Oct. 1, 2025
# Author: Ali Soliman
# Email: aasolima@uwaterloo.ca
# Student ID: 20951172
# Input: Methods accept typed parameters (e.g., body style, colour, add-on selection, mileage, discounts, and price actions) and raise TypeError/ValueError on invalid values.
# Output: mutators return None and update the object in place.
# Description: This file contains the test cases for the mutators of the mybmw class.

import unittest
from test import mybmwBaseTestCase
from mybmwClass.mybmw import mybmw


class TestSampleClassMutators(mybmwBaseTestCase):


    #typical1 typical edit_body testing. Ensures that the body style of the car can be changed to another valid style.
    def test_editbody_typical1_typical(self):
        car = self._mybmw_typical1
        car.edit_body("coupe")
        self.assertEqual(car.get_body(), "coupe")
    
    #typical1 unusual edit_body testing. Ensures that the body style of the car can be changed to another valid style, even if it is unusual.
    def test_editbody_typical1_unusual(self):
        car = self._mybmw_typical1
        car.edit_body("suv")
        self.assertEqual(car.get_body(), "suv")

        
    #typical1 invalid edit_body testing. Ensures that the body style of the car cannot be changed to an invalid style.
    def test_editbody_typical1_invalid(self):
        car = self._mybmw_typical1
        with self.assertRaises(ValueError):
            car.edit_body("motorcycle")

    # Typical1 typical edit_price testing. Ensures that the price of the car can be changed correctly.
    def test_editprice_typical1_typical(self):
        car = self._mybmw_typical1
        car.edit_price(5000.0, "-")
        self.assertAlmostEqual(car.get_price(), 75000.0)
    
    # Typical1 unusual edit_price testing. Ensures that the price of the car can be changed correctly, even with an unusual change.
    def test_editprice_typical1_unusual(self):
        car = self._mybmw_typical1
        car.edit_price(60000.0, "+")
        self.assertAlmostEqual(car.get_price(), 140000.0)

    # Typical1 invalid edit_price testing. Ensures that the price of the car cannot be changed to a negative value or a value that wouldn't work.
    def test_editprice_typical1_invalid(self):
        car = self._mybmw_typical1
        with self.assertRaises(ValueError):
            car.edit_price(-5000.0, "+")
 
    # Typical1 typical update_price testing. Ensures that the price of the car is updated correctly with a typical discount percentage.
    def test_updateprice_typical1_typical(self):
        car = self._mybmw_typical1
        car.update_price(5)
        self.assertAlmostEqual(car.get_price(), 76000.0)

    # Typical1 unusual update_price testing. Ensures that the price of the car is updated correctly with an unusual discount percentage.
    def test_updateprice_typical1_unusual(self):
        car = self._mybmw_typical1
        car.update_price(90)
        self.assertAlmostEqual(car.get_price(), 8000.0)

    # Typical1 invalid update_price testing. Ensures that the price of the car cannot be updated with an invalid discount percentage.
    def test_updateprice_typical1_invalid(self):
        car = self._mybmw_typical1
        with self.assertRaises(ValueError):
            car.update_price(-10)

    # Typical1 typical update_stock testing. Ensures that the stock of the car is updated correctly with a typical amount.
    def test_updatestock_typical1_typical(self):
        car = self._mybmw_typical1
        car.update_stock(1)
        self.assertEqual(car.get_inventory(), 99)    

    # Typical1 unusual update_stock testing. Ensures that the stock of the car is updated correctly with an unusual amount.
    def test_updatestock_typical1_unusual(self):
        car = self._mybmw_typical1
        car.update_stock(0)
        self.assertEqual(car.get_inventory(), 100)

    # Typical1 invalid update_stock testing. Ensures that the stock of the car cannot be updated with an invalid amount.
    def test_updatestock_typical1_invalid(self):
        car = self._mybmw_typical1
        with self.assertRaises(ValueError):
            car.update_stock(-200)

    # Typical1 typical usage testing. Ensures that the usage of the car is updated correctly with a typical value.
    def test_usage_typical1_typical(self):
        car = self._mybmw_typical1
        car.usage("new")
        self.assertAlmostEqual(car.get_usage(), "new")

    # Typical1 unusual usage testing. Ensures that the usage of the car is updated correctly with an unusual value.
    def test_usage_typical1_unusual(self):
        car = self._mybmw_typical1
        car.usage("used")
        self.assertAlmostEqual(car.get_usage(), "used")

    # Typical1 invalid usage testing. Ensures that the usage of the car cannot be updated with an invalid value.
    def test_usage_typical1_invalid(self):
        car = self._mybmw_typical1
        with self.assertRaises(ValueError):
            car.usage("brand new")

    # Typical1 typical set_kms testing. Ensures that the kms of the car can be set correctly.
    def test_setkms_typical1_typical(self):
        car = self._mybmw_typical1
        car.set_kms(3000.0)
        self.assertAlmostEqual(car.get_kms(), 3000.0)

    # Typical1 unusual set_kms testing. Ensures that the kms of the car can be set correctly, even with an unusual value.
    def test_setkms_typical1_unusual(self):
        car = self._mybmw_typical1
        car.set_kms(200000.0)
        self.assertAlmostEqual(car.get_kms(), 200000.0)

    # Typical1 invalid set_kms testing. Ensures that the kms of the car cannot be set to a negative value.
    def test_setkms_typical1_invalid(self):
        car = self._mybmw_typical1
        with self.assertRaises(ValueError):
            car.set_kms(-5000.0)

    # Typical1 typical edit_colour testing. Ensures that the colour of the car can be changed correctly.
    def test_editcolour_typical1_typical(self):
        car = self._mybmw_typical1
        car.edit_colour("white")
        self.assertEqual(car.get_colour(), "white")

    # Typical1 unusual edit_colour testing. Ensures that the colour of the car can be changed correctly, even with an unusual value.
    def test_editcolour_typical1_unusual(self):
        car = self._mybmw_typical1
        car.edit_colour("pink")
        self.assertEqual(car.get_colour(), "pink")

    # Typical1 invalid edit_colour testing. Ensures that the colour of the car cannot be changed to an invalid value.
    def test_editcolour_typical1_invalid(self):
        car = self._mybmw_typical1
        with self.assertRaises(ValueError):
            car.edit_colour("yellow")

    # Typical1 typical add_ons testing. Ensures that the add-ons of the car can be changed correctly.
    def test_addons_typical1_typical(self):
        car = self._mybmw_typical1
        car.edit_add_ons("Laser Headlights")
        self.assertIn("Laser Headlights", car.get_add_ons_selected())

    # Typical1 unusual add_ons testing. Ensures that the add-ons of the car can be changed correctly, even with an unusual value.
    def test_addons_typical1_unusual(self):
        car = self._mybmw_typical1
        car.edit_add_ons("M Performance Package")
        self.assertIn("M Performance Package", car.get_add_ons_selected())

    # Typical1 invalid add_ons testing. Ensures that the add-ons of the car cannot be changed to an invalid value.
    def test_addons_typical1_invalid(self):
        car = self._mybmw_typical1
        with self.assertRaises(ValueError):
            car.edit_add_ons("Sunroof")
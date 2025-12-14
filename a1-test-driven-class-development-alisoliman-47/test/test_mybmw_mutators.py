# test_sampleclass_accessors
#
# Author: Ali Soliman
# Email: aasolima@uwaterloo.ca
# Student ID: 20951172
#
# these are the unit tests for SampleClass


import unittest
from test import mybmwBaseTestCase
from mybmwClass.mybmw import mybmw


class TestSampleClassMutators(mybmwBaseTestCase):


    #TODO: comment
    def test_editbody_typical1_typical(self):
        car = self._mybmw_typical1
        car.edit_body("coupe")
        self.assertEqual(car.get_body(), "coupe")
    
    def test_editbody_typical1_unusual(self):
        car = self._mybmw_typical1
        car.edit_body("suv")
        self.assertEqual(car.get_body(), "suv")

    def test_editbody_typical1_invalid(self):
        car = self._mybmw_typical1
        with self.assertRaises(ValueError):
            car.edit_body("motorcycle")
#
    def test_editprice_typical1_typical(self):
        car = self._mybmw_typical1
        car.edit_price(5000.0, "-")
        self.assertAlmostEqual(car.get_price(), 75000.0)
    
    def test_editprice_typical1_unusual(self):
        car = self._mybmw_typical1
        car.edit_price(60000.0, "+")
        self.assertAlmostEqual(car.get_price(), 140000.0)

    def test_editprice_typical1_invalid(self):
        car = self._mybmw_typical1
        with self.assertRaises(ValueError):
            car.edit_price(-5000.0, "+")
 #
    def test_updateprice_typical1_typical(self):
        car = self._mybmw_typical1
        car.update_price(5)
        self.assertAlmostEqual(car.get_price(), 76000.0)

    def test_updateprice_typical1_unusual(self):
        car = self._mybmw_typical1
        car.update_price(90)
        self.assertAlmostEqual(car.get_price(), 8000.0)

    def test_updateprice_typical1_invalid(self):
        car = self._mybmw_typical1
        with self.assertRaises(ValueError):
            car.update_price(-10)
#
    def test_updatestock_typical1_typical(self):
        car = self._mybmw_typical1
        car.update_stock(1)
        self.assertEqual(car.get_inventory(), 99)    

    def test_updatestock_typical1_unusual(self):
        car = self._mybmw_typical1
        car.update_stock(0)
        self.assertEqual(car.get_inventory(), 100)

    def test_updatestock_typical1_invalid(self):
        car = self._mybmw_typical1
        with self.assertRaises(ValueError):
            car.update_stock(-200)
#
    def test_usage_typical1_typical(self):
        car = self._mybmw_typical1
        car.usage("new")
        self.assertAlmostEqual(car.get_usage(), "new")

    def test_usage_typical1_unusual(self):
        car = self._mybmw_typical1
        car.usage("used")
        self.assertAlmostEqual(car.get_usage(), "used")

    def test_usage_typical1_invalid(self):
        car = self._mybmw_typical1
        with self.assertRaises(ValueError):
            car.usage("brand new")
#
    def test_setkms_typical1_typical(self):
        car = self._mybmw_typical1
        car.set_kms(3000.0)
        self.assertAlmostEqual(car.get_kms(), 3000.0)

    def test_setkms_typical1_unusual(self):
        car = self._mybmw_typical1
        car.set_kms(200000.0)
        self.assertAlmostEqual(car.get_kms(), 200000.0)

    def test_setkms_typical1_invalid(self):
        car = self._mybmw_typical1
        with self.assertRaises(ValueError):
            car.set_kms(-5000.0)
#
    def test_editcolour_typical1_typical(self):
        car = self._mybmw_typical1
        car.edit_colour("white")
        self.assertEqual(car.get_colour(), "white")

    def test_editcolour_typical1_unusual(self):
        car = self._mybmw_typical1
        car.edit_colour("pink")
        self.assertEqual(car.get_colour(), "pink")

    def test_editcolour_typical1_invalid(self):
        car = self._mybmw_typical1
        with self.assertRaises(ValueError):
            car.edit_colour("yellow")
#
    def test_addons_typical1_typical(self):
        car = self._mybmw_typical1
        car.edit_add_ons("Laser Headlights")
        self.assertIn("Laser Headlights", car.get_add_ons_selected())
    
    def test_addons_typical1_unusual(self):
        car = self._mybmw_typical1
        car.edit_add_ons("M Performance Package")
        self.assertIn("M Performance Package", car.get_add_ons_selected())

    def test_addons_typical1_invalid(self):
        car = self._mybmw_typical1
        with self.assertRaises(ValueError):
            car.edit_add_ons("Sunroof")
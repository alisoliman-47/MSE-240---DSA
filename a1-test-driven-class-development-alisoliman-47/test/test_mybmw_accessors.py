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


class TestSampleClassAccessors(mybmwBaseTestCase):

    #TODO: comment
    def test_getname_typical1(self):
        car = self._mybmw_typical1
        self.assertEqual(car.get_name(), "2021 BMW M3 Competition")


    #TODO: comment
    def test_getprice_typical1(self):
        car = self._mybmw_typical1
        self.assertAlmostEqual(car.get_price(), 80000.0)


    #TODO: complete the test cases for the accessors
    def test_getbody_typical1(self):
        car = self._mybmw_typical1
        self.assertEqual(car.get_body(), "sedan")

    def test_getcolour_typical1(self):
        car = self._mybmw_typical1
        self.assertEqual(car.get_colour(), "black")

    def test_getkms_typical1(self):
        car = self._mybmw_typical1
        self.assertAlmostEqual(car.get_kms(), 0.0)

    def test_getinventory_typical1(self):
        car = self._mybmw_typical1
        self.assertEqual(car.get_inventory(), 100)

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

    def test_getadd_ons_prices_typical1(self):
        car = self._mybmw_typical1
        self.assertEqual(
            car.get_add_ons_prices(),
            [5500.0, 2500.0, 1800.0, 900.0, 700.0, 3200.0, 3800.0, 1500.0, 1200.0, 2200.0],
        )

    def test_getcolours_avail_typical1(self):
        car = self._mybmw_typical1
        self.assertEqual(
            car.get_colours_avail(),
            ["black", "white", "red", "orange", "pink", "blue", "purple", "pink"],
        )

    def test_getadd_ons_selected_typical1(self):
        car = self._mybmw_typical1
        self.assertEqual(car.get_add_ons_selected(), [])

    def test_find_stock_typical1(self):
        car = self._mybmw_typical1
        self.assertTrue(car.find_stock())

    def test_getname_typical2(self):
        car = self._mybmw_typical2
        self.assertEqual(car.get_name(), "2021 BMW M3 Competition")

    def test_getprice_typical2(self):
        car = self._mybmw_typical2
        self.assertAlmostEqual(car.get_price(), 80000.0)
    
    def test_getbody_typical2(self):
        car = self._mybmw_typical2
        self.assertEqual(car.get_body(), "coupe")
    
    def test_getcolour_typical2(self):
        car = self._mybmw_typical2
        self.assertEqual(car.get_colour(), "white")

    def test_getkms_typical2(self):
        car = self._mybmw_typical2
        self.assertAlmostEqual(car.get_kms(), 0.0)
    
    def test_getinventory_typical2(self):
        car = self._mybmw_typical2
        self.assertEqual(car.get_inventory(), 100)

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
    def test_getadd_ons_prices_typical2(self):
        car = self._mybmw_typical2
        self.assertEqual(
            car.get_add_ons_prices(),
            [5500.0, 2500.0, 1800.0, 900.0, 700.0, 3200.0, 3800.0, 1500.0, 1200.0, 2200.0],
        )
    
    def test_getcolours_avail_typical2(self):
        car = self._mybmw_typical2
        self.assertEqual(
            car.get_colours_avail(),
            ["black", "white", "red", "orange", "pink", "blue", "purple", "pink"],
        )

    def test_getadd_ons_selected_typical2(self):
        car = self._mybmw_typical2
        self.assertEqual(car.get_add_ons_selected(), [])

    def test_find_stock_typical2(self):
        car = self._mybmw_typical2
        self.assertTrue(car.find_stock()) 
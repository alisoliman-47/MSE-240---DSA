# __init__.py
# Assignment 1
# Written; Oct. 1, 2025
# Author: Ali Soliman
# Email: aasolima@uwaterloo.ca
# Student ID: 20951172
# Input: Typical cases to be tested on
# Output: Outputs the typical cases to be tested on throughout the different test files
# Description: This file contains the base test case class for the mybmw class. It sets up typical and unusual cases to be used in the test files.
import unittest
from mybmwClass.mybmw import mybmw


class mybmwBaseTestCase(unittest.TestCase):
    """
    Base class for mybmw test cases.
    Implements setUp() for every test case that inherits it.
    """
    
    def setUp(self):
        """ sets up typical and unusual cases"""

        # Typical case1
        self._mybmw_typical1 = mybmw("sedan", "black")

        # Typical case2
        self._mybmw_typical2 = mybmw("coupe", "white")
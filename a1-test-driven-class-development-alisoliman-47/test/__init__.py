# mybmw.py
# Assignment 1
# Written; Oct. 1, 2025
# Author: Ali Soliman
# Email: aasolima@uwaterloo.ca
# Student ID: 20951172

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
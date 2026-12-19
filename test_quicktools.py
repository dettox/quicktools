# test_quicktools.py
"""
Tests for quicktools module.
"""

import unittest
from quicktools import quicktools

class Testquicktools(unittest.TestCase):
    """Test cases for quicktools class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = quicktools()
        self.assertIsInstance(instance, quicktools)
        
    def test_run_method(self):
        """Test the run method."""
        instance = quicktools()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()

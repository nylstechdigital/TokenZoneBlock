# test_tokenzoneblock.py
"""
Tests for TokenZoneBlock module.
"""

import unittest
from tokenzoneblock import TokenZoneBlock

class TestTokenZoneBlock(unittest.TestCase):
    """Test cases for TokenZoneBlock class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = TokenZoneBlock()
        self.assertIsInstance(instance, TokenZoneBlock)
        
    def test_run_method(self):
        """Test the run method."""
        instance = TokenZoneBlock()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()

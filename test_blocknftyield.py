# test_blocknftyield.py
"""
Tests for BlockNFTYield module.
"""

import unittest
from blocknftyield import BlockNFTYield

class TestBlockNFTYield(unittest.TestCase):
    """Test cases for BlockNFTYield class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = BlockNFTYield()
        self.assertIsInstance(instance, BlockNFTYield)
        
    def test_run_method(self):
        """Test the run method."""
        instance = BlockNFTYield()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()

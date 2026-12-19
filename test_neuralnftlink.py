# test_neuralnftlink.py
"""
Tests for NeuralNFTLink module.
"""

import unittest
from neuralnftlink import NeuralNFTLink

class TestNeuralNFTLink(unittest.TestCase):
    """Test cases for NeuralNFTLink class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = NeuralNFTLink()
        self.assertIsInstance(instance, NeuralNFTLink)
        
    def test_run_method(self):
        """Test the run method."""
        instance = NeuralNFTLink()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()

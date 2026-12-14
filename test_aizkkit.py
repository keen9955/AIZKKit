# test_aizkkit.py
"""
Tests for AIZKKit module.
"""

import unittest
from aizkkit import AIZKKit

class TestAIZKKit(unittest.TestCase):
    """Test cases for AIZKKit class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = AIZKKit()
        self.assertIsInstance(instance, AIZKKit)
        
    def test_run_method(self):
        """Test the run method."""
        instance = AIZKKit()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()

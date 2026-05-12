# test_jupyterlite.py
"""
Tests for JupyterLite module.
"""

import unittest
from jupyterlite import JupyterLite

class TestJupyterLite(unittest.TestCase):
    """Test cases for JupyterLite class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = JupyterLite()
        self.assertIsInstance(instance, JupyterLite)
        
    def test_run_method(self):
        """Test the run method."""
        instance = JupyterLite()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()

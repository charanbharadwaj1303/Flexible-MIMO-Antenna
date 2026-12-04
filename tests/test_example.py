"""Tests of the reconstructed example using synthetic inputs."""
import importlib.util
from pathlib import Path
import unittest
spec = importlib.util.spec_from_file_location("example", Path(__file__).resolve().parents[1] / "examples/reconstructed/example.py")
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)
class ExampleTests(unittest.TestCase):
    def test_behaviour(self):
        self.assertAlmostEqual(m.return_loss_db(0.1), 20)
        self.assertEqual(m.return_loss_db(1), 0)
        self.assertTrue(__import__("math").isinf(m.return_loss_db(0)))
        with self.assertRaises(ValueError): m.return_loss_db(1.1)
if __name__ == "__main__":
    unittest.main()

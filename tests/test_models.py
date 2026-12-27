"""Exercise model integrity warnings with synthetic data and the supplied assets."""
from pathlib import Path
import runpy
import struct
import tempfile
import unittest


TOOLS = runpy.run_path(str(Path(__file__).resolve().parents[1] / "tools/check_models.py"))
inventory = TOOLS["inventory"]


def triangle(x: float) -> bytes:
    header = bytes(80) + struct.pack("<I", 1)
    return header + struct.pack("<12fH", 0, 0, 1, x, 2, 3, 2, 7, 6, 3, 4, 0, 0)


class ModelInventoryTests(unittest.TestCase):
    def test_identical_files_and_extent(self):
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp)
            for filename in ("a.stl", "b.stl"):
                (folder / filename).write_bytes(triangle(-1))
            result = inventory(folder)
            self.assertEqual(result["distinct_bytes"], 1)
            self.assertEqual(result["identical"], [["a.stl", "b.stl"]])
            self.assertEqual(result["models"][0]["extents"], [4, 5, 6])

    def test_corruption_is_not_an_empty_result(self):
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp)
            with self.assertRaises(ValueError):
                inventory(folder)
            for data in (b"", bytes(84), triangle(0)[:-1], triangle(float("nan"))):
                (folder / "bad.stl").write_bytes(data)
                with self.assertRaises(ValueError):
                    inventory(folder)

    def test_supplied_models_are_listed(self):
        result = inventory()
        self.assertEqual((result["files"], result["distinct_bytes"]), (23, 22))
        self.assertEqual(result["identical"], [["gripper_with_connector.stl", "gripper_with_male_connector.stl"]])


if __name__ == "__main__":
    unittest.main()

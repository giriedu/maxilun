"""Regression cases for the web model handoff. No Blender installation required."""
import json
import runpy
import struct
import unittest
from pathlib import Path

check = runpy.run_path(str(Path(__file__).resolve().parents[1] /
                          "skills/maxilun-blender/scripts/check_web_glb.py"))["check"]


def model(**fields):
    doc = {"asset": {"version": "2.0"}, "buffers": [{"byteLength": 36}],
           "bufferViews": [{"buffer": 0, "byteLength": 36}],
           "accessors": [{"bufferView": 0, "type": "VEC3", "count": 3, "componentType": 5126,
                          "min": [0, 0, 0], "max": [1, 1, 0]}],
           "meshes": [{"primitives": [{"attributes": {"POSITION": 0}}]}]}
    data = json.dumps({**doc, **fields}).encode()
    data += b" " * (-len(data) % 4)
    return (struct.pack("<4sIII4s", b"glTF", 2, 64 + len(data), len(data), b"JSON") +
            data + struct.pack("<I4s9f", 36, b"BIN\0", 0, 0, 0, 1, 0, 0, 0, 1, 0))


class WebGlb(unittest.TestCase):
    def test_embedded(self):
        self.assertEqual(check(model()), 1)

    def test_bad_export(self):
        for data in (model()[:-1], model(images=[{"uri": "remote.png"}]),
                     model(buffers=[{"byteLength": 36, "uri": "remote.bin"}]),
                     model(bufferViews=[{"buffer": 0, "byteLength": 37}]),
                     model(meshes=[]), model(asset={"version": "1.0"})):
            with self.subTest(length=len(data)), self.assertRaises(ValueError):
                check(data)


if __name__ == "__main__":
    unittest.main()

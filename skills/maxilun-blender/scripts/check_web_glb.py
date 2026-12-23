"""Check the self-contained GLB subset used by the web viewer before publishing."""
import argparse
import json
import struct
from pathlib import Path


def check(data):
    if len(data) < 20 or struct.unpack_from("<4sII", data) != (b"glTF", 2, len(data)):
        raise ValueError("Invalid GLB v2 header or total length")
    offset = 12
    chunks = []
    while offset < len(data):
        if len(data) - offset < 8:
            raise ValueError("Truncated chunk header")
        size, kind = struct.unpack_from("<I4s", data, offset)
        offset += 8
        if size % 4 or offset + size > len(data):
            raise ValueError("Invalid chunk alignment or size")
        chunks.append((kind, offset, size))
        offset += size
    if [c[0] for c in chunks] != [b"JSON", b"BIN\x00"]:
        raise ValueError("Expected a JSON chunk followed by embedded geometry")
    _, start, size = chunks[0]
    doc = json.loads(data[start:start + size].decode("utf-8"))
    if not isinstance(doc, dict) or not isinstance(doc.get("asset"), dict) or doc["asset"].get("version") != "2.0":
        raise ValueError("Expected a glTF 2.0 asset")
    buffers = doc.get("buffers")
    if not isinstance(buffers, list) or len(buffers) != 1 or not isinstance(buffers[0], dict) or "uri" in buffers[0]:
        raise ValueError("One embedded buffer required")
    length = buffers[0].get("byteLength")
    if type(length) is not int or length <= 0 or not 0 <= chunks[1][2] - length <= 3:
        raise ValueError("Binary buffer size mismatch")
    views = doc.get("bufferViews")
    if not isinstance(views, list) or not views:
        raise ValueError("Missing buffer views")
    for view in views:
        if not isinstance(view, dict) or view.get("buffer") != 0:
            raise ValueError("Invalid buffer reference")
        start, size = view.get("byteOffset", 0), view.get("byteLength")
        if type(start) is not int or type(size) is not int or start < 0 or size <= 0 or start + size > length:
            raise ValueError("Buffer view outside embedded data")
    images = doc.get("images", [])
    if not isinstance(images, list):
        raise ValueError("Invalid image list")
    for image in images:
        index = image.get("bufferView") if isinstance(image, dict) else None
        if type(index) is not int or not 0 <= index < len(views) or "uri" in image:
            raise ValueError("Images must use embedded buffer views")
    if not isinstance(doc.get("meshes"), list) or not doc["meshes"]:
        raise ValueError("Expected a mesh")
    return len(doc["meshes"])


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path)
    args = parser.parse_args()
    try:
        payload = args.file.read_bytes()
        print(f"{check(payload)} meshes, {len(payload)} bytes")
    except (ValueError, OSError) as error:
        parser.error(str(error))

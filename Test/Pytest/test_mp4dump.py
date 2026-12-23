import struct
import subprocess

import pytest

def box(box_type, payload):
    return struct.pack(">I4s", 8 + len(payload), box_type) + payload

@pytest.mark.parametrize("tfra_size", [12, 16, 20, 23])
def test_mp4dump_short_tfra(tmp_path, tfra_size):
    # a tfra too small for its fixed fields, followed by bytes that would be
    # read as a huge number_of_entry
    tfra = struct.pack(">I4sIIII", tfra_size, b"tfra", 0, 1, 0, 0x10000000)
    mp4 = tmp_path / "short-tfra.mp4"
    mp4.write_bytes(box(b"ftyp", b"isom\0\0\0\0isom") + box(b"mfra", tfra))
    output = subprocess.check_output(["mp4dump", str(mp4)], timeout=10)
    assert b"[tfra]" in output

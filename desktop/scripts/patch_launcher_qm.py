#!/usr/bin/env python3
"""Patch the embedded en_US .qm resource inside a solarus-launcher binary with zh_CN.qm."""

import struct
import sys


def main() -> None:
    if len(sys.argv) != 3:
        print(f"Usage: {sys.argv[0]} <solarus-launcher-binary> <zh_CN.qm>", file=sys.stderr)
        sys.exit(1)

    bin_path, qm_path = sys.argv[1], sys.argv[2]
    qm = open(qm_path, "rb").read()
    data = bytearray(open(bin_path, "rb").read())

    magic = bytes.fromhex("3cb86418caef9c95cd211cbf60a1bddd")
    idx = 0
    offsets = []
    while True:
        idx = data.find(magic, idx)
        if idx == -1:
            break
        offsets.append(idx)
        idx += 16

    if len(offsets) != 5:
        raise RuntimeError(f"Expected 5 embedded QM blobs, found {len(offsets)}: {offsets}")

    # Slot 1 corresponds to en_US (sorted alphabetically: de_DE, en_US, es_ES, fr_FR, pt_BR)
    off = offsets[1]
    orig_size = struct.unpack(">I", data[off - 4 : off])[0]
    if len(qm) > orig_size:
        raise RuntimeError(f"zh_CN.qm ({len(qm)} bytes) exceeds en_US slot ({orig_size} bytes)")

    data[off - 4 : off] = struct.pack(">I", len(qm))
    data[off : off + len(qm)] = qm
    data[off + len(qm) : off + orig_size] = b"\x00" * (orig_size - len(qm))

    with open(bin_path, "wb") as f:
        f.write(data)

    print(f"Successfully patched {bin_path} at offset {off} ({orig_size} -> {len(qm)} bytes)")


if __name__ == "__main__":
    main()

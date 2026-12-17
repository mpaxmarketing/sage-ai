#!/usr/bin/env python3
"""Print the byte size and SHA-256 of each file given.

Usage: python3 -I scripts/file_hash.py FILE [FILE ...]
Exit code 1 if a file cannot be read.
"""
import hashlib
import os
import sys


def describe(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return os.path.getsize(path), h.hexdigest()


def main(argv):
    if len(argv) < 2 or argv[1] in ("-h", "--help"):
        print(__doc__.strip())
        return 0 if len(argv) >= 2 else 1
    status = 0
    for path in argv[1:]:
        try:
            size, digest = describe(path)
        except OSError as e:
            print("ERROR %s: %s" % (path, e))
            status = 1
            continue
        print("%s\n  bytes: %d\n  sha256: %s" % (os.path.basename(path), size, digest))
    return status


if __name__ == "__main__":
    sys.exit(main(sys.argv))

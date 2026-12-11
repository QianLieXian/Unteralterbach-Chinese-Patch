"""Build a patch from an original APK and a signed APK with preserved compressed data."""

import argparse
import mmap
import re
import struct
from pathlib import Path
from zipfile import ZipFile


SIGNATURE = re.compile(r"(?i)^META-INF/(?:MANIFEST\.MF|[^/]+\.(?:SF|RSA|DSA|EC)|SIG-[^/]+)$")

def data_offset(archive, entry):
    filename_size, extra_size = struct.unpack_from("<HH", archive, entry.header_offset + 26)
    return entry.header_offset + 30 + filename_size + extra_size


def build(original, localized, output):
    with original.open("rb") as source, localized.open("rb") as target:
        with ZipFile(source) as source_zip, ZipFile(target) as target_zip:
            with mmap.mmap(source.fileno(), 0, access=mmap.ACCESS_READ) as source_data:
                with mmap.mmap(target.fileno(), 0, access=mmap.ACCESS_READ) as target_data:
                    with output.open("wb") as patch:
                        patch.write(b"UAB1")
                        end = 0
                        copied = 0
                        for entry in sorted(target_zip.infolist(), key=lambda item: item.header_offset):
                            if not entry.compress_size or SIGNATURE.match(entry.filename) or entry.filename not in source_zip.NameToInfo:
                                continue
                            original_entry = source_zip.getinfo(entry.filename)
                            length = entry.compress_size
                            if original_entry.compress_size != length:
                                raise ValueError(f"Compressed length changed for {entry.filename}")
                            start = data_offset(target_data, entry)
                            offset = data_offset(source_data, original_entry)
                            if source_data[offset:offset + length] != target_data[start:start + length]:
                                raise ValueError(f"Compressed data changed for {entry.filename}")
                            if start > end:
                                patch.write(struct.pack("<qq", -1, start - end))
                                patch.write(target_data[end:start])
                            patch.write(struct.pack("<qq", offset, length))
                            copied += length
                            end = start + length
                        if end < len(target_data):
                            patch.write(struct.pack("<qq", -1, len(target_data) - end))
                            patch.write(target_data[end:])
                        print(f"Reused {copied:,} bytes from the original APK.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    for argument in ("original", "localized", "output"):
        parser.add_argument(argument, type=Path)
    args = parser.parse_args()
    build(args.original, args.localized, args.output)

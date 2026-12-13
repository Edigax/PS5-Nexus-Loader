#!/usr/bin/env python3
"""Fetch the pinned Manager release; replace the embedded input only after verification."""
import argparse
import hashlib
import os
from pathlib import Path
import re
import tempfile
import urllib.request

VERSION = "1.0.0"
ASSET = f"ps5-nexus-manager-v{VERSION}.elf"
BASE = f"https://github.com/Edigax/PS5-Nexus-Manager/releases/download/ps5-nexus-manager-v{VERSION}"
ROOT = Path(__file__).resolve().parents[1]
LIMIT = 512 * 1024 * 1024

def fetch(url, limit):
    request = urllib.request.Request(url, headers={"User-Agent": "PS5-Nexus-Loader-build"})
    chunks = []
    size = 0
    with urllib.request.urlopen(request, timeout=60) as response:
        while True:
            chunk = response.read(min(1024 * 1024, limit + 1 - size))
            if not chunk:
                break
            chunks.append(chunk)
            size += len(chunk)
            if size > limit:
                raise ValueError("Dependency exceeds download size limit")
    return b"".join(chunks)

def expected_hash(text):
    matches = []
    for line in text.splitlines():
        parts = line.split()
        if len(parts) == 2 and parts[1].lstrip("*") == ASSET:
            if not re.fullmatch(r"[0-9a-fA-F]{64}", parts[0]):
                raise ValueError("Invalid Manager checksum")
            matches.append(parts[0].lower())
    if len(matches) != 1:
        raise ValueError("Expected exactly one checksum for the pinned Manager")
    return matches[0]

def validate(data, expected=None):
    if not 4 <= len(data) <= LIMIT or not data.startswith(b"\x7fELF"):
        raise ValueError("Manager is not a valid-size ELF input")
    if b"PLDMGR_VER:" + VERSION.encode() + b"\0" not in data:
        raise ValueError("Manager version marker does not match pinned version")
    if expected is not None and hashlib.sha256(data).hexdigest() != expected:
        raise ValueError("Manager checksum mismatch")

def install(data, destination):
    destination = Path(destination)
    name = None
    try:
        with tempfile.NamedTemporaryFile(dir=destination.parent, prefix=".manager-", suffix=".tmp", delete=False) as output:
            name = output.name
            output.write(data)
            output.flush()
            os.fsync(output.fileno())
        os.replace(name, destination)
    finally:
        if name and os.path.exists(name):
            os.unlink(name)

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--local", type=Path, help="Use an explicitly trusted locally built Manager ELF")
    args = parser.parse_args()
    if args.local:
        with args.local.open("rb") as source:
            data = source.read(LIMIT + 1)
        validate(data)
    else:
        try:
            digest = expected_hash(fetch(BASE + "/sha256sums.txt", 65536).decode("ascii"))
            data = fetch(BASE + "/" + ASSET, LIMIT)
            validate(data, digest)
        except Exception as exc:
            raise SystemExit(f"Pinned Manager {VERSION} unavailable or invalid: {exc}. Publish its ELF and sha256sums.txt first. Existing cached input was not used.")
    install(data, ROOT / "pldmgr.elf")
    print(f"Manager {VERSION} ready: {hashlib.sha256(data).hexdigest()}")

if __name__ == "__main__":
    main()

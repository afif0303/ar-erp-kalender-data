#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Sign a calendar data file with the vendor Ed25519 private key.

Development tool, not loaded by Odoo. Writes ``<file>.sig`` containing the base64 signature
of the exact bytes of ``<file>``, as verified by the module::

    python3 sign_data.py --key /secure/path/kalender_ed25519.pem v1/id.json [v1/my.json ...]

The key can be a PEM private key (PKCS8) or a file with the base64 raw 32-byte seed.
``--generate`` creates a new key pair and prints the base64 public key to embed in the module.
"""
import argparse
import base64
import os
import sys

from cryptography.hazmat.primitives import serialization
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey


def load_key(path):
    with open(path, 'rb') as handle:
        content = handle.read()
    if b'PRIVATE KEY' in content:
        return serialization.load_pem_private_key(content, password=None)
    return Ed25519PrivateKey.from_private_bytes(base64.b64decode(content.strip()))


def public_b64(key):
    raw = key.public_key().public_bytes(serialization.Encoding.Raw, serialization.PublicFormat.Raw)
    return base64.b64encode(raw).decode()


def main():
    parser = argparse.ArgumentParser(description="Sign calendar data files (Ed25519).")
    parser.add_argument('--key', required=True, help="Private key path (PEM or base64 seed)")
    parser.add_argument('--generate', action='store_true', help="Create a new key at --key first")
    parser.add_argument('files', nargs='*', help="JSON files to sign")
    args = parser.parse_args()
    if args.generate:
        if os.path.exists(args.key):
            sys.exit("%s already exists" % args.key)
        key = Ed25519PrivateKey.generate()
        pem = key.private_bytes(serialization.Encoding.PEM, serialization.PrivateFormat.PKCS8,
                                serialization.NoEncryption())
        fd = os.open(args.key, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
        with os.fdopen(fd, 'wb') as handle:
            handle.write(pem)
    key = load_key(args.key)
    print("public key: %s" % public_b64(key))
    for path in args.files:
        with open(path, 'rb') as handle:
            payload = handle.read()
        signature = base64.b64encode(key.sign(payload))
        with open(path + '.sig', 'wb') as handle:
            handle.write(signature + b'\n')
        print("signed %s" % path)


if __name__ == '__main__':
    main()

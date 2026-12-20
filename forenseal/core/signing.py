from pathlib import Path
from cryptography.exceptions import InvalidSignature
from cryptography.hazmat.primitives.asymmetric.ed25519 import (
    Ed25519PrivateKey,
    Ed25519PublicKey,
)

def sign_manifest(manifest_path: Path, private_key: Ed25519PrivateKey,)-> bytes:
    manifest_data = manifest_path.read_bytes()
    signature = private_key.sign(manifest_data)

    return signature

def save_signature(signature: bytes, signature_path: Path,):
    signature_path.write_bytes(signature)

def verify_signature(manifest_path: Path, signature_path: Path, public_key: Ed25519PublicKey)-> bool:
    manifest_data = manifest_path.read_bytes()
    signature = signature_path.read_bytes()

    try:
        public_key.verify(signature, manifest_data)
        return True
    except InvalidSignature:
        return False

from pathlib import Path

from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey

from forenseal.core.signing import verify_signature


manifest_path = Path("sealed/example_manifest.json")
signature_path = Path("sealed/example_manifest.sig")

# Generate an unrelated key pair
wrong_private_key = Ed25519PrivateKey.generate()
wrong_public_key = wrong_private_key.public_key()

# Try verifying with the wrong public key
result = verify_signature(
    manifest_path,
    signature_path,
    wrong_public_key,
)

print("Signature valid with wrong public key:", result)

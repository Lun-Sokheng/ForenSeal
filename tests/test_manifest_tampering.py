
from pathlib import Path

from forenseal.core.hashing import hash_file
from forenseal.core.keys import load_public_key
from forenseal.core.signing import verify_signature


evidence_path = Path("sample_evidence/example.txt")
manifest_path = Path("sealed/example_manifest.json")
signature_path = Path("sealed/example_manifest.sig")

# Save original manifest bytes
original_data = manifest_path.read_bytes()

try:
    # Step 1: Modify the manifest
    with open(manifest_path, "ab") as file:
        file.write(b"\n")

    # Step 2: Calculate evidence hash
    evidence_hash = hash_file(evidence_path)

    # Step 3: Read original hash from manifest
    import json

    manifest = __import__("json").loads(original_data)
    original_hash = manifest["sha-256"]

    print("Evidence hash matches:", evidence_hash == original_hash)

    # Step 4: Verify digital signature
    public_key = load_public_key()

    signature_valid = verify_signature(
        manifest_path,
        signature_path,
        public_key,
    )

    print("Manifest signature valid:", signature_valid)

finally:
    # Restore original manifest
    manifest_path.write_bytes(original_data)
    print("Original manifest restored.")

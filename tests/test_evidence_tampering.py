
import json
from pathlib import Path

from forenseal.core.hashing import hash_file
from forenseal.core.keys import load_public_key
from forenseal.core.signing import verify_signature


evidence_path = Path("sample_evidence/example.txt")
manifest_path = Path("sealed/example_manifest.json")
signature_path = Path("sealed/example_manifest.sig")

# Read the original evidence so we can restore it later
original_data = evidence_path.read_bytes()

try:
    # Step 1: Modify the evidence
    with open(evidence_path, "ab") as file:
        file.write(b"\nThis file has been tampered with!")

    # Step 2: Read the original fingerprint from manifest
    with open(manifest_path, "r") as file:
        manifest = json.load(file)

    original_hash = manifest["sha-256"]

    # Step 3: Calculate the new fingerprint
    current_hash = hash_file(evidence_path)

    # Step 4: Compare fingerprints
    print("Evidence hash matches:", current_hash == original_hash)

    # Step 5: Verify the manifest signature
    public_key = load_public_key()

    signature_valid = verify_signature(
        manifest_path,
        signature_path,
        public_key,
    )

    print("Manifest signature valid:", signature_valid)

finally:
    # Restore the original evidence
    evidence_path.write_bytes(original_data)
    print("Original evidence restored.")


from pathlib import Path

from forenseal.core.hashing import hash_file
from forenseal.core.signing import verify_signature
from forenseal.core.keys import load_public_key


evidence_path = Path("sample_evidence/missing.txt")
manifest_path = Path("sealed/example_manifest.json")
signature_path = Path("sealed/missing.sig")

# Test 1: Missing evidence
try:
    hash_file(evidence_path)

except FileNotFoundError:
    print("Missing evidence detected: True")


# Test 2: Missing signature
try:
    public_key = load_public_key()

    verify_signature(
        manifest_path,
        signature_path,
        public_key,
    )

except FileNotFoundError:
    print("Missing signature detected: True")


from pathlib import Path

from forenseal.core.verification import verify_evidence


evidence_path = Path("sample_evidence/example.txt")
manifest_path = Path("sealed/example_manifest.json")
signature_path = Path("sealed/example_manifest.sig")

# Save the original evidence
original_data = evidence_path.read_bytes()

try:
    # Modify the evidence
    with open(evidence_path, "ab") as file:
        file.write(b"\nTampered evidence")

    # Verify the modified evidence
    result = verify_evidence(
        evidence_path,
        manifest_path,
        signature_path
    )

    print("Verification after evidence tampering:", result)

except FileNotFoundError:
    print("Required file is missing.")

finally:
    # Restore the original evidence
    evidence_path.write_bytes(original_data)

    print("Original evidence restored.")

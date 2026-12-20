
from pathlib import Path

from forenseal.core.sealing import seal_evidence
from forenseal.core.keys import load_public_key
from forenseal.core.signing import verify_signature


result = seal_evidence(
    evidence_path=Path("sample_evidence/example.txt"),
    evidence_id="EVD-001",
    case_id="CASE-001",
    collector="Sokheng",
    output_folder=Path("sealed"),
)

print("\nEvidence sealed successfully!")
print("SHA-256:", result["fingerprint"])
print("Manifest:", result["manifest_path"])
print("Signature:", result["signature_path"])

# Test digital signature
public_key = load_public_key()

is_valid = verify_signature(
    result["manifest_path"],
    result["signature_path"],
    public_key,
)

print("Signature valid:", is_valid)

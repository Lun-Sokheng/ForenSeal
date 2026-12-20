
from pathlib import Path

from forenseal.core.verification import verify_evidence_detailed

result = verify_evidence_detailed(
    evidence_path=Path("sample_evidence/example2.txt"),
    manifest_path=Path("sealed/example2_manifest.json"),
    signature_path=Path("sealed/example2_manifest.sig")
)

print("Signature:", result["signature_result"])
print("SHA-256:", result["sha256_result"])
print("Failure reason:", result["failure_reason"])


from forenseal.core.report import generate_verification_report

report = generate_verification_report(
    evidence_id="EVD-001",
    case_id="CASE-001",
    filename="example.txt",
    sha256_result=True,
    signature_result="INVALID"
)

print(report)
print("\nOverall status:", report["overall_status"])

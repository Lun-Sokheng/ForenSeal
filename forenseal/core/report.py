import json
from pathlib import Path
from datetime import datetime, timezone


def generate_verification_report(
    evidence_id,
    case_id,
    filename,
    sha256_result,
    signature_result="PENDING",
    failure_reason=None
):

    verification_time = datetime.now(timezone.utc).isoformat()
      
    if not sha256_result or signature_result == "INVALID":
        overall_status = "FAIL"

    elif signature_result == "PENDING":
        overall_status = "PENDING"

    elif signature_result == "VALID":
        overall_status = "PASS"

    else:
        overall_status = "FAIL"

    report = { 
         "evidence_id": evidence_id,
        "case_id": case_id,
        "filename": filename,
        "sha256_verification": sha256_result,
        "digital_signature_verification": signature_result,
        "overall_status": overall_status,
        "verification_timestamp": verification_time,
        "failure_reason": failure_reason
    }
    return report

def save_verification_report(report, report_path):

    report_path = Path( report_path)


    report_path.parent.mkdir(parents=True, exist_ok=True)

    with open(report_path, "x") as file:
        json.dump(report, file, indent=4)
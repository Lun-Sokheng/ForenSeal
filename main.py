from pathlib import Path
from datetime import datetime
from forenseal.core.keys import initialize_keys
from forenseal.core.sealing import seal_evidence
from forenseal.core.custody import record_custody_event, load_custody_history, verify_custody
from forenseal.core.verification import verify_evidence_detailed
from forenseal.core.report import generate_verification_report, save_verification_report


def key_management():
    print("\n========== KEY MANAGEMENT ==========")
    try:
        initialize_keys()
    except SystemExit as error:
        print(f"Key management error: {error}")

def seal_evidence_menu():
    print("\n========== SEAL EVIDENCE ==========")

    # Get evidence information
    evidence_path = input("Enter evidence file path: ").strip()
    evidence_id = input("Enter evidence ID: ").strip()
    case_id = input("Enter case ID: ").strip()
    collector = input("Enter collector name: ").strip()

    # Check required information
    if not evidence_path or not evidence_id or not case_id or not collector:
        print("All fields are required.")
        return

    try:
        # Seal the evidence
        result = seal_evidence(
            evidence_path=Path(evidence_path),
            evidence_id=evidence_id,
            case_id=case_id,
            collector=collector,
            output_folder=Path("sealed")
        )

        # Record custody event after successful sealing
        record_custody_event(
            evidence_id=evidence_id,
            case_id=case_id,
            action="SEALED",
            performed_by=collector
        )

        print("\nEvidence sealed successfully!")
        print("SHA-256:", result["fingerprint"])
        print("Manifest:", result["manifest_path"])
        print("Signature:", result["signature_path"])
        print("Custody event recorded.")

    except FileNotFoundError as error:
        print(f"\nFile error: {error}")

    except FileExistsError as error:
        print(f"\nFile already exists: {error}")

    except SystemExit as error:
        print(f"\nKey error: {error}")


def verify_evidence_menu():
    print("\n========== VERIFY EVIDENCE ==========")

    evidence_path = input("Enter evidence file path: ").strip()
    manifest_path = input("Enter manifest file path: ").strip()
    signature_path = input("Enter signature file path: ").strip()

    if not evidence_path or not manifest_path or not signature_path:
        print("All file paths are required.")
        return

    try:
        # Verify evidence
        result = verify_evidence_detailed(
            evidence_path=Path(evidence_path),
            manifest_path=Path(manifest_path),
            signature_path=Path(signature_path)
        )

        record = result["record"]

        # Get evidence information
        if record is not None:
            evidence_id = record["evidence_id"]
            case_id = record["case_id"]
        else:
            evidence_id = "UNKNOWN"
            case_id = "UNKNOWN"

        filename = Path(evidence_path).name

        # Generate verification report
        report = generate_verification_report(
            evidence_id=evidence_id,
            case_id=case_id,
            filename=filename,
            sha256_result=result["sha256_result"],
            signature_result=result["signature_result"],
            failure_reason=result["failure_reason"]
        )

        # Create report filename
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        report_path = Path("reports") / f"{evidence_id}_{timestamp}.json"

        # Save report
        save_verification_report(report, report_path)

        # Record custody event
        action = (
        "VERIFICATION_PASSED"
        if report["overall_status"] == "PASS"
        else "VERIFICATION_FAILED"
        )

        record_custody_event(
            evidence_id=evidence_id,
            case_id=case_id,
            action=action,
            performed_by="Investigator"
        )

        # Display results
        print("\n========== VERIFICATION RESULTS ==========")
        print("Evidence ID:", evidence_id)
        print("Case ID:", case_id)
        print("SHA-256 verification:", result["sha256_result"])
        print("Digital signature:", result["signature_result"])
        print("Overall status:", report["overall_status"])
        print("Failure reason:", result["failure_reason"])
        print("Report saved:", report_path)

    except FileExistsError as error:
        print(f"\nReport already exists: {error}")


def view_custody_menu():
    print("\n========== CHAIN OF CUSTODY ==========")

    evidence_id = input("Enter Evidence ID: ").strip()
    case_id = input("Enter Case ID: ").strip()

    if not evidence_id or not case_id:
        print("\nEvidence ID and Case ID are required.")
        return

    try:
        records = load_custody_history()

        filtered_records = []

        for record in records:
            if (
                record["evidence_id"] == evidence_id
                and record["case_id"] == case_id
            ):
                filtered_records.append(record)

        if not filtered_records:
            print("\nNo custody records found for this evidence.")
            return

        for index, record in enumerate(filtered_records, start=1):
            print(f"\n----- Event {index} -----")
            print("Evidence ID:", record["evidence_id"])
            print("Case ID:", record["case_id"])
            print("Action:", record["action"])
            print("Performed by:", record["performed_by"])
            print("Received by:", record["received_by"])
            print("Timestamp:", record["timestamp"])
            print("Previous hash:", record["previous_hash"])
            print("Record hash:", record["record_hash"])

    except FileNotFoundError as error:
        print(f"\nCustody error: {error}")

def verify_custody_menu():
    print("\n========== VERIFY CHAIN OF CUSTODY ==========")

    try:
        result = verify_custody()

        if result:
            print("\nCustody chain integrity: VALID")
            print("All custody records passed verification.")

        else:
            print("\nCustody chain integrity: INVALID")
            print("Tampering or broken hash links detected.")

    except FileNotFoundError as error:
        print(f"\nCustody error: {error}")

def transfer_evidence_menu():
    print("\n========== TRANSFER EVIDENCE ==========")

    evidence_id = input("Enter evidence ID: ").strip()
    case_id = input("Enter case ID: ").strip()
    performed_by = input("Transferred by: ").strip()
    received_by = input("Received by: ").strip()

    if not evidence_id or not case_id or not performed_by or not received_by:
        print("\nAll fields are required.")
        return

    if performed_by.lower() == received_by.lower():
        print("\nThe sender and receiver cannot be the same person.")
        return

    try:
        # First, check the integrity of the custody log.
        if not verify_custody():
            print("\nTransfer rejected: Custody log integrity is INVALID.")
            return

        records = load_custody_history()

        current_custodian = None
        history_valid = True

        # Find the current custodian of this evidence.
        for record in records:
            if (
                record["evidence_id"] == evidence_id
                and record["case_id"] == case_id
            ):

                if record["action"] == "SEALED":
                    if current_custodian is None:
                        current_custodian = record["performed_by"]

                elif record["action"] == "TRANSFERRED":
                    if (
                        current_custodian is None
                        or record["performed_by"].lower() != current_custodian.lower()
                        or not record["received_by"]
                    ):
                        history_valid = False
                        break

                    current_custodian = record["received_by"]

        if current_custodian is None:
            print("\nEvidence not found. Please check the Evidence ID and Case ID.")
            return

        if not history_valid:
            print("\nTransfer rejected: Previous transfer history is invalid.")
            return

        # Check whether the sender is the current custodian.
        if performed_by.lower() != current_custodian.lower():
            print("\nTransfer rejected!")
            print("Current custodian:", current_custodian)
            print("Person attempting transfer:", performed_by)
            return

        # Record the transfer.
        event = record_custody_event(
            evidence_id=evidence_id,
            case_id=case_id,
            action="TRANSFERRED",
            performed_by=performed_by,
            received_by=received_by
        )

        print("\nEvidence transfer recorded successfully!")
        print("Evidence ID:", event["evidence_id"])
        print("Transferred by:", event["performed_by"])
        print("Received by:", event["received_by"])
        print("Timestamp:", event["timestamp"])
        print("Record hash:", event["record_hash"])

    except FileNotFoundError as error:
        print(f"\nCustody error: {error}")

def main():
    while True:
        print("\n========================================")
        print("              FORENSEAL")
        print(" Digital Forensic Evidence Protection")
        print("========================================")
        print("1. Key Management")
        print("2. Seal Evidence")
        print("3. Verify Evidence")
        print("4. View Chain of Custody")
        print("5. Verify Chain of Custody")
        print("6. Transfer Evidence")
        print("7. Exit")

        choice = input("\nSelect an option: ").strip()

        if choice == "1":
            key_management()

        elif choice == "2":
            seal_evidence_menu()

        elif choice == "3":
            verify_evidence_menu()

        elif choice == "4":
            view_custody_menu()

        elif choice == "5":
            verify_custody_menu()

        elif choice == "6":
            transfer_evidence_menu()

        elif choice == "7":
            print("\nThank you for using ForenSeal.")
            break

        else:
            print("\nInvalid option. Please select 1-7.")

if __name__ == "__main__":
    main()

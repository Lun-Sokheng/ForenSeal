
# Functions for verifying digital evidence

import json
from pathlib import Path

from .hashing import hash_file
from .keys import load_public_key
from .signing import verify_signature


def verify_file(evidence_path, manifest_path):
    evidence_path = Path(evidence_path)
    manifest_path = Path(manifest_path)

    with open(manifest_path, "r") as file:
        record = json.load(file)

    original_hash = record["sha-256"]
    current_hash = hash_file(evidence_path)

    return current_hash == original_hash


def verify_evidence_detailed(evidence_path, manifest_path, signature_path):

    evidence_path = Path(evidence_path)
    manifest_path = Path(manifest_path)
    signature_path = Path(signature_path)

    result = {
        "signature_result": "INVALID",
        "sha256_result": None,
        "original_hash": None,
        "current_hash": None,
        "failure_reason": None,
        "record": None
    }

    try:
        # Step 1: Check required files
        if not evidence_path.is_file():
            raise FileNotFoundError("Evidence file not found.")

        if not manifest_path.is_file():
            raise FileNotFoundError("Manifest file not found.")

        if not signature_path.is_file():
            raise FileNotFoundError("Signature file not found.")

        # Step 2: Load the public key
        public_key = load_public_key()

        # Step 3: Verify digital signature
        signature_valid = verify_signature(
            manifest_path,
            signature_path,
            public_key
        )

        if not signature_valid:
            result["failure_reason"] = "Digital signature is invalid."
            return result

        result["signature_result"] = "VALID"

        # Step 4: Read the verified manifest
        with open(manifest_path, "r") as file:
            record = json.load(file)

        result["record"] = record

        # Step 5: Compare evidence hashes
        original_hash = record["sha-256"]
        current_hash = hash_file(evidence_path)

        result["original_hash"] = original_hash
        result["current_hash"] = current_hash

        result["sha256_result"] = (
            current_hash == original_hash
        )

        if not result["sha256_result"]:
            result["failure_reason"] = "Evidence file has been modified."

        return result

    except (FileNotFoundError, json.JSONDecodeError, KeyError, ValueError) as error:
        result["failure_reason"] = str(error)
        return result


def verify_evidence(evidence_path, manifest_path, signature_path):

    result = verify_evidence_detailed(
        evidence_path,
        manifest_path,
        signature_path
    )

    return (
        result["signature_result"] == "VALID"
        and result["sha256_result"] is True
    )


from pathlib import Path

from .hashing import hash_file
from .manifest import save_manifest
from .keys import load_private_key
from .signing import sign_manifest, save_signature


def seal_evidence(evidence_path: Path, evidence_id: str, case_id: str, collector: str, output_folder: Path):
    evidence_path = Path(evidence_path)
    output_folder = Path(output_folder)

    if not evidence_path.is_file():
        raise FileNotFoundError("Evidence file does not exist.")

    output_folder.mkdir(parents=True, exist_ok=True)

    manifest_path = output_folder / f"{evidence_path.stem}_manifest.json"
    signature_path = output_folder / f"{evidence_path.stem}_manifest.sig"

    if manifest_path.exists() or signature_path.exists():
        raise FileExistsError("Sealed evidence files already exist.")

    # Step 1: Calculate SHA-256 fingerprint
    fingerprint = hash_file(evidence_path)

    # Step 2: Create manifest
    save_manifest(
        evidence_path,
        fingerprint,
        manifest_path,
        evidence_id,
        case_id,
        collector,
    )

    # Step 3: Load collector's private key
    private_key = load_private_key()

    # Step 4: Sign manifest
    signature = sign_manifest(manifest_path, private_key)

    # Step 5: Save digital signature
    save_signature(signature, signature_path)

    return {
        "fingerprint": fingerprint,
        "manifest_path": manifest_path,
        "signature_path": signature_path,
    }

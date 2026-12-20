# ForenSeal

# ForenSeal
### Digital Forensic Evidence Protection System

## 1. Overview

ForenSeal is a Python-based digital forensic evidence protection system designed to help preserve the integrity and authenticity of digital evidence and maintain its chain of custody.

The system uses cryptographic hashing and digital signatures to detect unauthorized modifications to evidence. It also records evidence-handling activities in a hash-linked custody log to support accountability and traceability during forensic investigations.

## 2. Problem Statement

Digital forensic evidence must remain reliable throughout an investigation. However, evidence files may be accidentally or intentionally modified, and inadequate documentation of evidence handling can make it difficult to establish accountability.

ForenSeal addresses these challenges by providing cryptographic mechanisms for evidence integrity verification, digital signature verification, and chain-of-custody tracking.

## 3. Objectives

- Generate SHA-256 fingerprints for digital evidence.
- Create evidence manifests containing important evidence metadata.
- Use Ed25519 digital signatures to protect manifest authenticity and integrity.
- Verify evidence files against their recorded fingerprints.
- Generate verification reports.
- Maintain a hash-linked chain-of-custody log.
- Validate custody records and evidence transfers.

## 4. Features

- **Evidence Sealing:** Calculates the SHA-256 hash of an evidence file and creates a JSON manifest.
- **Digital Signing:** Signs the evidence manifest using an Ed25519 private key.
- **Evidence Verification:** Checks the evidence fingerprint and digital signature.
- **Verification Reports:** Generates JSON reports containing verification results.
- **Chain of Custody:** Records evidence-handling events, timestamps, and responsible individuals.
- **Custody Integrity Verification:** Uses SHA-256 hash linking to detect modifications to custody records.
- **Evidence Transfer:** Records transfers and checks whether the sender is the current recorded custodian.
- **Key Management:** Generates and manages the Ed25519 key pair.

## 5. Cryptographic Techniques

| Technique | Purpose |
|---|---|
| SHA-256 | Generates evidence fingerprints and custody record hashes. |
| Ed25519 | Creates and verifies digital signatures for evidence manifests. |

### SHA-256

ForenSeal calculates a SHA-256 hash of each evidence file. The resulting fingerprint is stored in the evidence manifest and used during verification to detect changes to the evidence.

### Ed25519

ForenSeal uses an Ed25519 key pair consisting of a private key and a public key.

- The private key signs the evidence manifest.
- The public key verifies the digital signature.

The private key is password-protected and stored separately from the public key.

### Hash-Linked Chain of Custody

Each custody event contains a record hash and a previous hash. The previous hash connects the current event to the preceding event, creating a hash chain.

This structure helps detect unauthorized modifications to custody records.

## 6. System Architecture

ForenSeal is organized into separate Python modules:

- `hashing.py` — Calculates SHA-256 fingerprints.
- `manifest.py` — Creates evidence manifests.
- `keys.py` — Generates and loads cryptographic keys.
- `signing.py` — Signs and verifies manifests.
- `sealing.py` — Coordinates evidence sealing.
- `verification.py` — Performs evidence verification.
- `custody.py` — Records and verifies chain-of-custody events.
- `report.py` — Generates verification reports.
- `main.py` — Provides the command-line interface.

## 7. Project Structure

```text
ForenSeal/
├── main.py
├── requirements.txt
├── README.md
├── .gitignore
├── forenseal/
│   └── core/
│       ├── hashing.py
│       ├── manifest.py
│       ├── keys.py
│       ├── signing.py
│       ├── sealing.py
│       ├── verification.py
│       ├── custody.py
│       └── report.py
├── tests/
├── keys/
├── sealed/
├── reports/
└── custody_data/
```

## 8. Requirements

- Python 3.14.0 or a compatible Python version.
- `cryptography` Python package.
- PowerShell, Command Prompt, or another terminal.

## 9. Installation

Clone the repository:

```bash
git clone https://github.com/Lun-Sokheng/ForenSeal.git
cd ForenSeal
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate it on Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## 10. Usage

Start ForenSeal:

```bash
python main.py
```

The application provides the following menu options:

1. Key Management
2. Seal Evidence
3. Verify Evidence
4. View Chain of Custody
5. Verify Chain of Custody
6. Transfer Evidence
7. Exit

Follow the prompts displayed by the application.

## 11. Testing

Run the individual test modules using:

```bash
python -m tests.test_custody
```

Other test modules can be executed using the same pattern.

The tests cover cryptographic operations, evidence verification, custody integrity, and error-handling scenarios.

## 12. Limitations

- ForenSeal is an academic prototype, not a certified forensic platform.
- Digital signatures protect manifest authenticity but do not independently prove that the original evidence was collected correctly.
- The custody hash chain is tamper-evident, not completely tamper-proof. An attacker capable of rewriting the entire log and recalculating its hashes may be able to conceal modifications.
- Transfer validation checks recorded custodian names but does not independently authenticate people's identities.
- Private-key security depends on protecting the key and its password.

## 13. Contributors

- **Sokheng Lun** — Evidence hashing, manifest generation, digital signatures, sealing, and related implementation.
- **Ea Ienghork** — Chain-of-custody functionality and verification report implementation.

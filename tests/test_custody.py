
import json
from pathlib import Path
from tempfile import TemporaryDirectory

from forenseal.core.custody import (
    record_custody_event,
    verify_custody
)

with TemporaryDirectory() as temp_dir:

    log_path = Path(temp_dir) / "custody_log.json"

    record_custody_event(
        "EVD-001", "CASE-001", "SEALED",
        "Sokheng", log_path=log_path
    )

    record_custody_event(
        "EVD-001", "CASE-001", "TRANSFERRED",
        "Sokheng", "Investigator A", log_path
    )

    # Read custody log
    with open(log_path, "r") as file:
        data = json.load(file)

    # Break the connection to the previous record
    data["records"][1]["previous_hash"] = "fake_hash"

    # Save modified log
    with open(log_path, "w") as file:
        json.dump(data, file, indent=4)

    result = verify_custody(log_path)

    print("Custody verification after breaking hash link:", result)


from pathlib import Path
from tempfile import TemporaryDirectory

from forenseal.core.custody import (
    load_custody_history,
    verify_custody
)

with TemporaryDirectory() as temp_dir:

    log_path = Path(temp_dir) / "missing_log.json"

    try:
        load_custody_history(log_path)

    except FileNotFoundError as error:
        print("Missing log detected:", error)

    try:
        verify_custody(log_path)

    except FileNotFoundError as error:
        print("Verification handled missing log:", error)

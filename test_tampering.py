import json
import shutil

from pathlib import Path
from forenseal.core.custody import verify_custody

# Original custody log
original_log = Path("custody_data/custody_log.json")

# Create a separate test copy
test_log = Path("custody_data/custody_log_test.json")

shutil.copyfile(original_log, test_log)

# Open the copied log
with open(test_log, "r") as file:
    data = json.load(file)

# Change the first record
data["records"][0]["action"] = "MODIFIED"

# Save the modified copy
with open(test_log, "w") as file:
    json.dump(data, file, indent=4)

# Verify the modified log
result = verify_custody(test_log)

print("Tampering detected:", result is False)
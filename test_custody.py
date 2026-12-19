
from forenseal.core.custody import load_custody_history
from forenseal.core.custody import verify_custody
history = load_custody_history()

print("\nCustody history:")

for record in history:
    print(record)
result = verify_custody()

print("Custody log valid:", result)
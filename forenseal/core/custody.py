import json
import hashlib

from pathlib import Path
from datetime import datetime, timezone

def record_custody_event(
    evidence_id,
    case_id,
    action,
    performed_by,
    received_by=None,
    log_path=None
):
    if log_path is None:
        log_path = Path("custody_data") / "custody_log.json"
    else:
        log_path = Path(log_path)
        
    log_path.parent.mkdir(parents=True, exist_ok=True)


    if log_path.exists():
        with open(log_path, "r") as file:
            data = json.load(file)
    else:
        data = {"records":[]}
        
    timestamp = datetime.now(timezone.utc).isoformat()

    event = {
        "evidence_id" : evidence_id,
        "case_id" : case_id,
        "action" : action,
        "performed_by" : performed_by,
        "received_by" : received_by,
        "timestamp" : timestamp
    }
    records = data["records"]

    if records:
        previous_hash = records[-1]["record_hash"]
    else:
        previous_hash = None
    event["previous_hash"] = previous_hash
    

    event_data = json.dumps(event, sort_keys=True)
    record_hash= hashlib.sha256(event_data.encode("utf-8")).hexdigest()
    event["record_hash"] = record_hash
    records.append(event)
    with open(log_path, "w")  as file:
        json.dump(data,file,indent=4)

    return event


def load_custody_history(log_path=None):

    if log_path is None:
        log_path = Path("custody_data") / "custody_log.json"
    else:
        log_path = Path(log_path)
    
    if not log_path.exists():
        raise FileNotFoundError("Custody log file not found.")
    
    with open (log_path, "r") as file:
        data = json.load(file)


    return data["records"]
def verify_custody(log_path=None):

    records = load_custody_history(log_path)

    
    for index in range(len(records)):

        record = records[index]

        
        if index == 0:
            if record["previous_hash"] is not None:
                return False
        else:
            previous_record = records[index - 1]

            if record["previous_hash"] != previous_record["record_hash"]:
                return False

      
        stored_hash = record["record_hash"]

        event = record.copy()
        del event["record_hash"]

        event_data = json.dumps(event, sort_keys=True)

        calculated_hash = hashlib.sha256(
            event_data.encode("utf-8")
        ).hexdigest()

        if calculated_hash != stored_hash:
            return False

    return True

    


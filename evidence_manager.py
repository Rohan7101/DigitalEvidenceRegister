import hashlib
from pathlib import Path
from storage import load_records, save_records

def register_evidence():
    cases = load_records("data/cases.json")
    evidence_list = load_records("data/evidence.json")

    if cases is None or evidence_list is None:
        return
    evidence_id = input("Enter Evidence ID: ").strip()
    case_id = input("Enter Case ID: ").strip()

    if not evidence_id or not case_id:
        print("Evidence ID and Case ID are required.")
        return

    for evidence in evidence_list:
        if evidence["evidence_id"] == evidence_id:
            print("Error: Evidence ID already exists.")
            return

    if not any(case["case_id"] == case_id for case in cases):
        print("Error: Case ID does not exist.")
        return

    filename = input("Enter evidence file path: ").strip()
    file_path = Path(filename)

    try:
        hash_value = hashlib.sha256()

        with file_path.open("rb") as file:
            while True:
                chunk = file.read(4096)
                if not chunk:
                    break
                hash_value.update(chunk)

        new_evidence = {
            "evidence_id": evidence_id,
            "case_id": case_id,
            "filename": file_path.name,
            "file_size": file_path.stat().st_size,
            "sha256": hash_value.hexdigest()
        }

        evidence_list.append(new_evidence)

        if save_records("data/evidence.json", evidence_list):
            print("Evidence registered successfully!")

    except (FileNotFoundError, PermissionError, OSError) as error:
        print("Error reading evidence file:", error)

def search_evidence():
    evidence_list = load_records("data/evidence.json")

    if evidence_list is None:
        return

    evidence_id = input("Enter Evidence ID to search: ").strip()

    for evidence in evidence_list:
        if evidence["evidence_id"] == evidence_id:
            print("\nEvidence Found!")
            print("Evidence ID:", evidence["evidence_id"])
            print("Case ID:", evidence["case_id"])
            print("Filename:", evidence["filename"])
            print("File Size:", evidence["file_size"], "bytes")
            print("SHA-256:", evidence["sha256"])
            return

    print("Evidence not found.")

def verify_evidence():
    evidence_list = load_records("data/evidence.json")

    if evidence_list is None:
        return

    evidence_id = input("Enter Evidence ID: ").strip()

    for evidence in evidence_list:
        if evidence["evidence_id"] == evidence_id:

            filename = input("Enter evidence file path: ").strip()
            file_path = Path(filename)

            try:
                hash_value = hashlib.sha256()

                with open(file_path, "rb") as file:
                    while True:
                        chunk = file.read(4096)

                        if not chunk:
                            break

                        hash_value.update(chunk)

                current_hash = hash_value.hexdigest()
                original_hash = evidence["sha256"]

                if current_hash == original_hash:
                    print("Integrity Verified: Hashes match.")
                else:
                    print("Warning: Hash mismatch! File content has changed.")

            except (FileNotFoundError, PermissionError, OSError) as error:
                print("Error reading file:", error)

            return

    print("Evidence ID not found.")



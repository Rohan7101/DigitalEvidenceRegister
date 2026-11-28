from datetime import datetime
from storage import load_records, save_records

def register_case():
    cases = load_records("data/cases.json")

    if cases is None:
        return
    case_id = input("Enter Case ID: ").strip()

    if not case_id:
        print("Case ID cannot be empty.")
        return

    for case in cases:
        if case["case_id"] == case_id:
            print("Error: Case ID already exists.")
            return

    submitted_by = input("Submitted By: ").strip()
    description = input("Case Description: ").strip()

    if not submitted_by or not description:
        print("All fields are required.")
        return

    new_case = {
        "case_id": case_id,
        "received_at": datetime.now().isoformat(timespec="seconds"),
        "submitted_by": submitted_by,
        "description": description
    }
    cases.append(new_case)
    if save_records("data/cases.json", cases):
        print("Case registered successfully!")

def search_case():
    cases = load_records("data/cases.json")

    if cases is None:
        return

    case_id = input("Enter Case ID to search: ").strip()

    for case in cases:
        if case["case_id"] == case_id:
            print("\nCase Found!")
            print("Case ID:", case["case_id"])
            print("Received At:", case["received_at"])
            print("Submitted By:", case["submitted_by"])
            print("Description:", case["description"])
            return

    print("Case not found.")


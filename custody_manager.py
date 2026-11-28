from datetime import datetime
from storage import load_records, save_records


def record_custody():
    evidence_list = load_records("data/evidence.json")
    custody_list = load_records("data/custody.json")

    if evidence_list is None or custody_list is None:
        return

    evidence_id = input("Enter Evidence ID: ").strip()

    found = False

    for evidence in evidence_list:
        if evidence["evidence_id"] == evidence_id:
            found = True
            break

    if not found:
        print("Error: Evidence ID does not exist.")
        return

    given_by = input("Given By: ").strip()
    received_by = input("Received By: ").strip()
    purpose = input("Purpose of Transfer: ").strip()

    if not given_by or not received_by or not purpose:
        print("All fields are required.")
        return

    if given_by == received_by:
        print("Giver and receiver cannot be the same.")
        return

    transfer = {
        "evidence_id": evidence_id,
        "given_by": given_by,
        "received_by": received_by,
        "timestamp": datetime.now().isoformat(timespec="seconds"),
        "purpose": purpose
    }

    custody_list.append(transfer)

    if save_records("data/custody.json", custody_list):
        print("Custody transfer recorded successfully!")

def generate_report():
    evidence_list = load_records("data/evidence.json")
    custody_list = load_records("data/custody.json")

    if evidence_list is None or custody_list is None:
        return

    evidence_id = input("Enter Evidence ID: ").strip()

    selected_evidence = None

    for evidence in evidence_list:
        if evidence["evidence_id"] == evidence_id:
            selected_evidence = evidence
            break

    if selected_evidence is None:
        print("Evidence not found.")
        return

    filename = "reports/" + evidence_id + "_report.txt"

    try:
        with open(filename, "w") as report:
            report.write("DIGITAL EVIDENCE CUSTODY REPORT\n")
            report.write("===============================\n\n")

            report.write("Evidence ID: " + evidence_id + "\n")
            report.write("Case ID: " + selected_evidence["case_id"] + "\n")
            report.write("Filename: " + selected_evidence["filename"] + "\n")
            report.write("File Size: " + str(selected_evidence["file_size"]) + " bytes\n")
            report.write("SHA-256: " + selected_evidence["sha256"] + "\n\n")

            report.write("CUSTODY HISTORY\n")
            report.write("---------------\n")

            count = 0

            for transfer in custody_list:
                if transfer["evidence_id"] == evidence_id:
                    count += 1
                    report.write("\nTransfer " + str(count) + "\n")
                    report.write("Given By: " + transfer["given_by"] + "\n")
                    report.write("Received By: " + transfer["received_by"] + "\n")
                    report.write("Date/Time: " + transfer["timestamp"] + "\n")
                    report.write("Purpose: " + transfer["purpose"] + "\n")

            if count == 0:
                report.write("No custody transfers recorded.\n")

        print("Report generated successfully!")
        print("Saved at:", filename)

    except (OSError, PermissionError) as error:
        print("Error generating report:", error)

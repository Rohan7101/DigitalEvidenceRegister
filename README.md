# Digital Evidence Intake and Chain-of-Custody Register

## 1. Project Overview

Digital Evidence Intake and Chain-of-Custody Register is a Python-based, menu-driven application developed for a small digital-forensics lab.

It helps register cases, maintain evidence records, calculate SHA-256 hashes, record custody transfers, search records, verify evidence integrity, and generate custody reports.

This is an educational administrative prototype, not a forensic acquisition tool.

## 2. Technologies Used

- Python 3.11.7
- JSON for data storage
- hashlib for SHA-256 hashing
- pathlib for file handling
- datetime for timestamps
- pytest for basic automated testing
- Visual Studio Code

## 3. Application Features

1. **Register Case:** Create a case with a unique Case ID, submission details, description, and received timestamp.
2. **Register Evidence:** Link evidence to a case and record its filename, file size, and SHA-256 hash.
3. **Record Custody Transfer:** Record the giver, receiver, timestamp, and purpose of a transfer.
4. **Search Records:** Search cases and evidence using their unique IDs.
5. **Verify Evidence Integrity:** Compare a selected file's current SHA-256 hash with the stored hash.
6. **Generate Custody Report:** Create a text report containing evidence information and recorded custody history.
7. **Exit:** Close the application.

## 4. Project Structure

```text
DigitalEvidenceRegister/
├── data/
│   ├── cases.json
│   ├── evidence.json
│   └── custody.json
├── samples/
│   └── sample_evidence.txt
├── reports/
├── tests/
│   └── test_application.py
├── main.py
├── case_manager.py
├── evidence_manager.py
├── custody_manager.py
├── storage.py
├── requirements.txt
├── README.md
├── AI_VERIFICATION_LOG.md
└── .gitignore
```

A local `.venv` directory is used for the Python virtual environment.

## 5. How to Run

1. Open the project folder in VS Code.
2. Select the project's Python interpreter from `.venv/bin/python`.
3. Open `main.py`.
4. Click **Run Python File**.
5. Select an option from the displayed menu.
6. Follow the instructions shown in the terminal.

The application stores its records in the `data` folder. Run it with the project root as the working directory.

## 6. Example Workflow

1. Register a new case with ID `CASE001`.
2. Register evidence `EV001` under `CASE001`.
3. Provide the path to an existing sample evidence file.
4. Record a custody transfer for `EV001`.
5. Search for `EV001` to view its details.
6. Verify the file's integrity using SHA-256.
7. Generate a custody report using menu Option 6.
8. Open the generated report in the `reports` folder.

## 7. Testing

The project uses pytest for automated testing.

Five basic tests verify:

- Saving JSON records
- Loading JSON records
- Handling missing files
- Handling invalid JSON
- Rejecting an incorrect JSON record structure

All five tests passed during development.

## 8. Error Handling

The application includes checks for:

- Duplicate case and evidence IDs
- Missing evidence files
- Invalid case or evidence references
- Empty required inputs
- JSON reading and formatting errors
- File permission and access errors

## 9. AI Verification

The `AI_VERIFICATION_LOG.md` file documents the evaluation of questionable technical claims related to digital evidence, hashing, and legal admissibility.

The project uses Python's standard SHA-256 implementation rather than relying on unsupported forensic API claims.

## 10. Limitations

- JSON files do not provide tamper-proof storage.
- The application does not authenticate individual users.
- Custody transfers are recorded but do not independently prove handler identity.
- Hash verification compares file contents against a stored reference hash.
- The application is not intended to establish legal admissibility.
- It is not a replacement for validated forensic tools or procedures.

## 11.Screenshots
![alt text](image.png)

![alt text](image-1.png)

![alt text](image-2.png)

![alt text](image-3.png)

![alt text](image-4.png)

![alt text](image-5.png)

## 12. Conclusion

The project demonstrates Python programming concepts including functions, file handling, JSON storage, exception handling, hashing, loops, conditional statements, and automated testing.

It provides a simple administrative system for recording digital evidence information and custody history.

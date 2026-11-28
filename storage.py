import json

def load_records(filename):
    try:
        with open(filename, "r") as file:
            records = json.load(file)

        if not isinstance(records, list):
            print("Error: Invalid record format")
            return None

        return records

    except (FileNotFoundError, json.JSONDecodeError, PermissionError) as error:
        print("Error reading file:", error)
        return None

def save_records(filename, records):
    try:
        with open(filename, "w") as file:
            json.dump(records, file, indent=4)
        return True

    except (OSError, TypeError) as error:
        print("Error saving file:", error)
        return False

from storage import load_records, save_records

def test_save_records(tmp_path):
    filename = tmp_path / "test.json"
    records = [{"case_id": "CASE001"}]

    result = save_records(filename, records)

    assert result is True
    assert filename.exists()


def test_load_records(tmp_path):
    filename = tmp_path / "test.json"
    filename.write_text('[{"case_id": "CASE001"}]')

    records = load_records(filename)

    assert records[0]["case_id"] == "CASE001"


def test_missing_file(tmp_path):
    filename = tmp_path / "missing.json"

    result = load_records(filename)

    assert result is None


def test_invalid_json(tmp_path):
    filename = tmp_path / "invalid.json"
    filename.write_text("This is not JSON")

    result = load_records(filename)

    assert result is None


def test_invalid_record_format(tmp_path):
    filename = tmp_path / "invalid_format.json"
    filename.write_text('{"case_id": "CASE001"}')

    result = load_records(filename)

    assert result is None

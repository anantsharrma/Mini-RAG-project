
from app.ingestion.identity import calculate_file_hash


def test_same_file_has_same_hash(tmp_path):
    file_path = tmp_path / "sample.txt"

    file_path.write_text(
        "Hello RAG engineering",
        encoding="utf-8",
    )

    first_hash = calculate_file_hash(file_path)
    second_hash = calculate_file_hash(file_path)

    assert first_hash == second_hash

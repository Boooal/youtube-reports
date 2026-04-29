import pytest

from youtube_reports.csv_loader import load_rows


def test_load_single_file(make_csv):
    """Строки из одного файла загружаются корректно с правильными именами полей."""
    path = make_csv(
        "a.csv",
        "v1,18.0,30,100,10,3",
        "v2,10.0,40,200,20,5",
    )
    rows = load_rows([path])
    assert len(rows) == 2
    assert rows[0]["title"] == "v1"
    assert rows[0]["ctr"] == "18.0"
    assert rows[0]["retention_rate"] == "30"


def test_load_multiple_files_combined(make_csv):
    """Строки из нескольких файлов объединяются в один список в порядке файлов."""
    a = make_csv("a.csv", "v1,18.0,30,100,10,3")
    b = make_csv("b.csv", "v2,10.0,40,200,20,5", "v3,15.0,35,300,30,4")
    rows = load_rows([a, b])
    assert [r["title"] for r in rows] == ["v1", "v2", "v3"]


def test_missing_file_raises(tmp_path):
    """Несуществующий файл вызывает FileNotFoundError."""
    with pytest.raises(FileNotFoundError):
        load_rows([tmp_path / "missing.csv"])

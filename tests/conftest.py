from pathlib import Path

import pytest

CSV_HEADER = "title,ctr,retention_rate,views,likes,avg_watch_time"


@pytest.fixture
def make_csv(tmp_path: Path):
    """Создаёт csv-файл с переданными строками тела (без заголовка)."""

    def _make(name: str, *rows: str) -> Path:
        path = tmp_path / name
        body = "\n".join(rows)
        path.write_text(f"{CSV_HEADER}\n{body}\n", encoding="utf-8")
        return path

    return _make

import csv
from collections.abc import Iterable
from pathlib import Path


def load_rows(paths: Iterable[Path | str]) -> list[dict[str, str]]:
    """Прочитать csv-файлы и вернуть объединённый список строк-словарей.
    Файлы читаются последовательно.
    Поднимает FileNotFoundError, если хотя бы один путь не существует.
    """
    rows: list[dict[str, str]] = []
    for path in paths:
        with open(path, encoding="utf-8-sig", newline="") as f:
            rows.extend(csv.DictReader(f))
    return rows

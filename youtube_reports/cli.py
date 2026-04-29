import argparse
import sys
from pathlib import Path

from . import reports as _reports  # noqa: F401 -- триггерит регистрацию встроенных отчётов
from .csv_loader import load_rows
from .output import render
from .reports.registry import registered_names, report_by_name
from .reports.reports_loader import load_custom_reports


def _build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="youtube-reports",
        description="Формирует отчёты по метрикам видео YouTube из csv-файлов.",
    )
    parser.add_argument(
        "--files",
        type=Path,
        nargs="+",
        required=True,
        metavar="FILE",
        help="один или несколько csv-файлов с метриками",
    )
    parser.add_argument(
        "--report",
        required=True,
        choices=registered_names(),
        help="название отчёта",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    load_custom_reports()
    args = _build_parser().parse_args(argv)
    try:
        rows = load_rows(args.files)
    except FileNotFoundError as exc:
        print(f"error: file not found: {exc.filename}", file=sys.stderr)
        return 2

    report = report_by_name(args.report)
    print(render(report.generate(rows)))
    return 0

from tabulate import tabulate

from .reports.base import ReportResult


def render(result: ReportResult) -> str:
    return tabulate(result.rows, headers=result.headers, tablefmt="grid")

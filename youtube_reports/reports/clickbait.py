from .base import Report
from .registry import register

CTR_THRESHOLD = 15.0
RETENTION_THRESHOLD = 40.0


@register("clickbait")
class ClickbaitReport(Report):
    """Видео с высоким CTR (> 15) и низким удержанием (< 40), сортировка по убыванию CTR."""

    show_columns = ["title", "ctr", "retention_rate"]
    sort_by = "ctr"
    sort_reverse = True

    def build(self, rows):
        return [
            r
            for r in rows
            if float(r["ctr"]) > CTR_THRESHOLD and float(r["retention_rate"]) < RETENTION_THRESHOLD
        ]

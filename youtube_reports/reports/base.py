from dataclasses import dataclass


@dataclass(frozen=True)
class ReportResult:
    headers: list[str]
    rows: list[list[object]]


class Report:
    """Базовый класс отчёта с автоматической фильтрацией столбцов и сортировкой.

    Подкласс настраивается через атрибуты класса и при необходимости
    переопределяет build().

    Атрибуты класса:
        show_columns: столбцы для вывода. "__all__" — все столбцы из CSV;
                      список строк — только указанные, в порядке из show_columns.
        sort_by:      имя столбца для сортировки. Числовые значения сравниваются
                      как float, остальные — лексикографически. None — без сортировки.
                      Может быть любым столбцом CSV, в том числе не входящим в show_columns.
        sort_reverse: направление сортировки. True — по убыванию.
    """

    show_columns: list[str] | str = "__all__"
    sort_by: str | None = None
    sort_reverse: bool = False

    def generate(self, rows: list[dict[str, str]]) -> ReportResult:
        """Принимает все строки CSV, возвращает отфильтрованный и отсортированный ReportResult."""
        if self.sort_by and rows:

            def _key(r: dict[str, str]) -> float | str:
                try:
                    return float(r[self.sort_by])
                except (ValueError, TypeError):
                    return r[self.sort_by]

            rows = sorted(rows, key=_key, reverse=self.sort_reverse)

        all_headers = list(rows[0].keys()) if rows else []
        if self.show_columns != "__all__":
            headers = [h for h in self.show_columns if h in all_headers]
        else:
            headers = all_headers

        filtered = [{k: row[k] for k in headers} for row in rows]
        result = self.build(filtered)
        out_headers = list(result[0].keys()) if result else headers
        return ReportResult(
            headers=out_headers,
            rows=[list(row.values()) for row in result],
        )

    def build(self, rows: list[dict[str, str]]) -> list[dict[str, str]]:
        """Точка расширения для кастомной логики. Переопредели, чтобы дополнительно
        фильтровать или преобразовывать строки. Получает уже отсортированные и
        отфильтрованные по столбцам строки; возвращает изменённый список строк."""
        return rows

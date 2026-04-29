from youtube_reports.reports.clickbait import ClickbaitReport


def test_filters_high_ctr_low_retention():
    """Отчёт включает только строки с высоким CTR и низким удержанием."""
    rows = [
        {"title": "click", "ctr": "20", "retention_rate": "30"},
        {"title": "low_ctr", "ctr": "10", "retention_rate": "30"},
        {"title": "high_retention", "ctr": "20", "retention_rate": "60"},
    ]
    result = ClickbaitReport().generate(rows)
    assert [r[0] for r in result.rows] == ["click"]


def test_excludes_boundary_ctr_equal_15():
    """Строка с CTR равным пороговому значению не попадает в отчёт."""
    rows = [{"title": "boundary", "ctr": "15", "retention_rate": "10"}]
    assert ClickbaitReport().generate(rows).rows == []


def test_excludes_boundary_retention_equal_40():
    """Строка с удержанием равным пороговому значению не попадает в отчёт."""
    rows = [{"title": "boundary", "ctr": "30", "retention_rate": "40"}]
    assert ClickbaitReport().generate(rows).rows == []


def test_sorts_by_ctr_descending():
    """Результаты отсортированы по CTR от большего к меньшему."""
    rows = [
        {"title": "low", "ctr": "16", "retention_rate": "20"},
        {"title": "high", "ctr": "25", "retention_rate": "20"},
        {"title": "mid", "ctr": "20", "retention_rate": "20"},
    ]
    result = ClickbaitReport().generate(rows)
    assert [r[0] for r in result.rows] == ["high", "mid", "low"]


def test_empty_input_returns_empty_rows():
    """Пустой ввод возвращает пустые строки и заголовки."""
    result = ClickbaitReport().generate([])
    assert result.rows == []
    assert result.headers == []


def test_extra_csv_columns_are_ignored():
    """Лишние колонки из CSV не попадают в результат."""
    rows = [
        {
            "title": "x",
            "ctr": "20",
            "retention_rate": "30",
            "views": "100",
            "likes": "10",
            "avg_watch_time": "3",
        }
    ]
    result = ClickbaitReport().generate(rows)
    assert result.rows == [["x", "20", "30"]]

import pytest

from youtube_reports.cli import main


def test_smoke_clickbait_report(make_csv, capsys):
    """Отчёт фильтрует строки: подходящие попадают в вывод, неподходящие — нет."""
    path = make_csv(
        "a.csv",
        "Click hit,20.0,30,100,10,3",
        "Watched fully,10.0,80,200,20,5",
    )
    code = main(["--files", str(path), "--report", "clickbait"])
    out = capsys.readouterr().out
    assert code == 0
    assert "Click hit" in out
    assert "Watched fully" not in out


def test_combines_multiple_files(make_csv, capsys):
    """Строки из нескольких файлов объединяются в один отчёт."""
    a = make_csv("a.csv", "From A,20.0,30,100,10,3")
    b = make_csv("b.csv", "From B,18.0,25,200,20,4")
    code = main(["--files", str(a), str(b), "--report", "clickbait"])
    out = capsys.readouterr().out
    assert code == 0
    assert "From A" in out
    assert "From B" in out


def test_missing_file_returns_2(tmp_path, capsys):
    """Несуществующий файл даёт код возврата 2 и имя файла в stderr."""
    code = main(["--files", str(tmp_path / "missing.csv"), "--report", "clickbait"])
    err = capsys.readouterr().err
    assert code == 2
    assert "missing.csv" in err


def test_unknown_report_exits_with_2(make_csv):
    """Неизвестное имя отчёта вызывает SystemExit с кодом 2."""
    path = make_csv("a.csv", "v,18.0,30,100,10,3")
    with pytest.raises(SystemExit) as exc:
        main(["--files", str(path), "--report", "no_such"])
    assert exc.value.code == 2

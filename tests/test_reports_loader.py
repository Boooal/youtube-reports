from youtube_reports.reports import registry as reg
from youtube_reports.reports import reports_loader


def test_valid_plugin_registers(tmp_path, monkeypatch):
    """Файл из custom_reports с @register добавляет класс в реестр."""
    plugin = tmp_path / "my_plugin.py"
    plugin.write_text(
        "from youtube_reports.reports.registry import register\n"
        "from youtube_reports.reports.base import Report, ReportResult\n"
        "\n"
        "@register('my_plugin')\n"
        "class MyPlugin(Report):\n"
        "    def build(self, rows): return ReportResult([], [])\n",
        encoding="utf-8",
    )
    monkeypatch.setattr(reports_loader, "_REPORTS_DIR", tmp_path)
    monkeypatch.setattr(reg, "REGISTRY", {})

    reports_loader.load_custom_reports()

    assert "my_plugin" in reg.REGISTRY


def test_broken_plugin_does_not_raise(tmp_path, monkeypatch, capsys):
    """Файл плагина с ошибкой не роняет приложение — пишет предупреждение в stderr."""
    plugin = tmp_path / "broken.py"
    plugin.write_text("raise RuntimeError('oops')\n", encoding="utf-8")
    monkeypatch.setattr(reports_loader, "_REPORTS_DIR", tmp_path)
    monkeypatch.setattr(reg, "REGISTRY", {})

    reports_loader.load_custom_reports()

    err = capsys.readouterr().err
    assert "broken.py" in err


def test_underscore_files_are_skipped(tmp_path, monkeypatch, capsys):
    """Файлы с именем _*.py игнорируются загрузчиком — в stderr нет предупреждений."""
    (tmp_path / "_private.py").write_text(
        "raise RuntimeError('should not load')\n", encoding="utf-8"
    )
    monkeypatch.setattr(reports_loader, "_REPORTS_DIR", tmp_path)
    monkeypatch.setattr(reg, "REGISTRY", {})

    reports_loader.load_custom_reports()

    assert capsys.readouterr().err == ""


def test_missing_dir_does_not_raise(tmp_path, monkeypatch):
    """Если директория custom_reports отсутствует, загрузчик завершается без ошибки."""
    monkeypatch.setattr(reports_loader, "_REPORTS_DIR", tmp_path / "nonexistent")
    monkeypatch.setattr(reg, "REGISTRY", {})

    reports_loader.load_custom_reports()

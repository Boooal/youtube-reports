import pytest

from youtube_reports.reports import registry as reg
from youtube_reports.reports.base import Report, ReportResult


class _Stub(Report):
    def build(self, rows):
        return ReportResult([], [])


def test_clickbait_is_registered_by_default():
    """Отчёт clickbait присутствует в реестре после импорта модуля."""
    assert "clickbait" in reg.REGISTRY


def test_names_returns_sorted(monkeypatch):
    """registered_names() возвращает имена в алфавитном порядке."""
    monkeypatch.setattr(reg, "REGISTRY", {"b": _Stub, "a": _Stub})
    assert reg.registered_names() == ["a", "b"]


def test_register_adds_class(monkeypatch):
    """Декоратор @register добавляет класс в реестр под указанным именем."""
    monkeypatch.setattr(reg, "REGISTRY", {})

    @reg.register("custom")
    class Custom(_Stub):
        pass

    assert reg.REGISTRY == {"custom": Custom}


def test_duplicate_registration_raises(monkeypatch):
    """Повторная регистрация одного имени вызывает ValueError."""
    monkeypatch.setattr(reg, "REGISTRY", {})

    @reg.register("dup")
    class _First(_Stub):
        pass

    with pytest.raises(ValueError, match="already registered"):

        @reg.register("dup")
        class _Second(_Stub):
            pass

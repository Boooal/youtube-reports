from collections.abc import Callable

from .base import Report

REGISTRY: dict[str, type[Report]] = {}


def register(name: str) -> Callable[[type[Report]], type[Report]]:
    """Декоратор для регистрации класса отчёта под заданным именем."""

    def wrapper(cls: type[Report]) -> type[Report]:
        if name in REGISTRY:
            raise ValueError(f"report {name!r} is already registered")
        REGISTRY[name] = cls
        return cls

    return wrapper


def registered_names() -> list[str]:
    return sorted(REGISTRY)


def report_by_name(name: str) -> Report:
    return REGISTRY[name]()

import functools
from collections.abc import Callable
from datetime import datetime
from typing import Any, TypeVar, cast

F = TypeVar("F", bound=Callable[..., Any])


def log_action(func: F) -> F:
    """Записывает вызов функции, аргументы и результат в audit.log."""

    @functools.wraps(func)
    def wrapper(*args: Any, **kwargs: Any) -> Any:
        timestamp = datetime.now().isoformat(timespec="seconds")
        arguments = f"args={args!r}, kwargs={kwargs!r}"
        try:
            result = func(*args, **kwargs)
        except Exception as error:
            with open("audit.log", "a", encoding="utf-8") as log_file:
                log_file.write(
                    f"[{timestamp}] {func.__name__}; {arguments}; "
                    f"ERROR: {type(error).__name__}: {error}\n"
                )
            raise

        with open("audit.log", "a", encoding="utf-8") as log_file:
            log_file.write(
                f"[{timestamp}] {func.__name__}; {arguments}; "
                f"result={result!r}\n"
            )
        return result

    return cast(F, wrapper)

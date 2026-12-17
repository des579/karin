from typing import Any, Coroutine

class CancelledError(BaseException):
    pass

class Task:
    def __init__(self, *args: Any, **kwargs: Any) -> None:
        pass

    def cancel(self) -> bool:
        pass

class Event:
    def __init__(self) -> None:
        pass

    def is_set(self) -> bool:
        pass

    def set(self) -> None:
        pass

    def clear(self) -> None:
        pass

    async def wait(self) -> bool:
        pass


class Lock:
    def __init__(self) -> None:
        pass

    def locked(self) -> bool:
        pass

    async def acquire(self) -> bool:
        pass

    def release(self) -> None:
        pass

    async def __aenter__(self) -> "Lock":
        pass

    async def __aexit__(self, *args: Any) -> None:
        pass


def sleep(t: float) -> Any:
    pass


def sleep_ms(t: int) -> Any:
    pass


def create_task(coro: Coroutine[Any, Any, Any]) -> Task:
    pass


async def gather(*aws: Coroutine[Any, Any, Any] | Task) -> list[Any]:
    pass


async def wait_for(aw: Coroutine[Any, Any, Any] | Task, timeout: float) -> Any:
    pass


def run(coro: Coroutine[Any, Any, Any]) -> Any:
    pass
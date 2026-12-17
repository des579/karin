import time as _time

_TICKS_MAX = 0x3FFFFFFF  # 30-bit MicroPython ticks wrap (0 .. 2^30 - 1)
_TICKS_HALF = (_TICKS_MAX + 1) // 2


def sleep(seconds: float) -> None:
    _time.sleep(seconds)


def sleep_ms(ms: int) -> None:
    if ms > 0:
        _time.sleep(ms / 1000.0)


def sleep_us(us: int) -> None:
    if us > 0:
        _time.sleep(us / 1_000_000.0)


def ticks_ms() -> int:
    return (_time.monotonic_ns() // 1_000_000) & _TICKS_MAX


def ticks_us() -> int:
    return (_time.monotonic_ns() // 1_000) & _TICKS_MAX


def ticks_cpu() -> int:
    return _time.monotonic_ns() & _TICKS_MAX


def ticks_add(ticks: int, delta: int) -> int:
    return (ticks + delta) & _TICKS_MAX


def ticks_diff(ticks1: int, ticks2: int) -> int:
    diff = (ticks1 - ticks2) & _TICKS_MAX
    return ((diff + _TICKS_HALF) & _TICKS_MAX) - _TICKS_HALF


def time() -> int:
    return int(_time.time())


def time_ns() -> int:
    return _time.time_ns()


def gmtime(secs: int | None = None) -> tuple[int, int, int, int, int, int, int, int]:
    t = _time.gmtime(secs)
    return (t.tm_year, t.tm_mon, t.tm_mday, t.tm_hour, t.tm_min, t.tm_sec, t.tm_wday, t.tm_yday)


def localtime(secs: int | None = None) -> tuple[int, int, int, int, int, int, int, int]:
    t = _time.localtime(secs)
    return (t.tm_year, t.tm_mon, t.tm_mday, t.tm_hour, t.tm_min, t.tm_sec, t.tm_wday, t.tm_yday)


def mktime(t: tuple[int, ...]) -> int:
    # Accept MicroPython 8-tuple or standard 9-tuple
    if len(t) == 8:
        t = (*t, -1)
    return int(_time.mktime(t))  # type: ignore[arg-type]

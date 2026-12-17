from typing import Any

# --- Memory access ---

class _RawMem:
    """Stub for subscriptable raw memory access (`mem8`, `mem16`, `mem32`)."""

    def __init__(self) -> None:
        self._store: dict[int, int] = {}

    def __getitem__(self, addr: int) -> int:
        return self._store.get(addr, 0)

    def __setitem__(self, addr: int, value: int) -> None:
        self._store[addr] = value


mem8: _RawMem = _RawMem()
mem16: _RawMem = _RawMem()
mem32: _RawMem = _RawMem()


def mem_backup(region: int = 0) -> Any:
    return None


# --- Reset related functions ---


def reset() -> None:
    pass


def soft_reset() -> None:
    pass


def reset_cause() -> int:
    return 0


def bootloader(value: Any = None) -> None:
    pass


# --- Interrupt related functions ---


def disable_irq() -> Any:
    return None


def enable_irq(state: Any) -> None:
    pass


# --- Power related functions ---


def freq(hz: int | None = None) -> int:
    return 0


def idle() -> None:
    pass


def sleep() -> None:
    pass


def lightsleep(time_ms: int | None = None) -> None:
    pass


def deepsleep(time_ms: int | None = None) -> None:
    pass


def wake_reason() -> int:
    return 0


def wake_pins() -> tuple[int, ...]:
    return ()


# --- Miscellaneous functions ---


def unique_id() -> bytes:
    return b""


def time_pulse_us(pin: Any, pulse_level: int, timeout_us: int = 1000000) -> int:
    return 0


def bitstream(
    pin: Any,
    encoding: int,
    timing: tuple[int, int, int, int],
    data: bytes | bytearray | memoryview,
) -> None:
    pass


def rng() -> int:
    return 0


# --- Constants ---

# IRQ wake values
IDLE: int = 1
SLEEP: int = 2
DEEPSLEEP: int = 3

# Reset causes
PWRON_RESET: int = 0
HARD_RESET: int = 1
WDT_RESET: int = 2
DEEPSLEEP_RESET: int = 3
SOFT_RESET: int = 4

# Wake-up reasons
WLAN_WAKE: int = 0
PIN_WAKE: int = 1
RTC_WAKE: int = 2


# --- Classes ---


class Pin:
    def __init__(self, *args: Any, **kwargs: Any) -> None:
        pass


class Signal:
    def __init__(self, *args: Any, **kwargs: Any) -> None:
        pass


class ADC:
    def __init__(self, *args: Any, **kwargs: Any) -> None:
        pass


class ADCBlock:
    def __init__(self, *args: Any, **kwargs: Any) -> None:
        pass


class DAC:
    def __init__(self, *args: Any, **kwargs: Any) -> None:
        pass


class PWM:
    def __init__(self, *args: Any, **kwargs: Any) -> None:
        pass


class UART:
    def __init__(self, *args: Any, **kwargs: Any) -> None:
        pass


class SPI:
    def __init__(self, *args: Any, **kwargs: Any) -> None:
        pass


class I2C:
    def __init__(self, *args: Any, **kwargs: Any) -> None:
        pass


class I2CTarget:
    def __init__(self, *args: Any, **kwargs: Any) -> None:
        pass


class I2S:
    def __init__(self, *args: Any, **kwargs: Any) -> None:
        pass


class CAN:
    def __init__(self, *args: Any, **kwargs: Any) -> None:
        pass


class RTC:
    def __init__(self, *args: Any, **kwargs: Any) -> None:
        pass


class Timer:
    def __init__(self, *args: Any, **kwargs: Any) -> None:
        pass


class Counter:
    def __init__(self, *args: Any, **kwargs: Any) -> None:
        pass


class Encoder:
    def __init__(self, *args: Any, **kwargs: Any) -> None:
        pass


class WDT:
    def __init__(self, *args: Any, **kwargs: Any) -> None:
        pass


class SD:
    def __init__(self, *args: Any, **kwargs: Any) -> None:
        pass


class SDCard:
    def __init__(self, *args: Any, **kwargs: Any) -> None:
        pass


class USBDevice:
    def __init__(self, *args: Any, **kwargs: Any) -> None:
        pass
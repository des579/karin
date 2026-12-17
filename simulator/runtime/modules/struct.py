import struct as _struct
from typing import Any


def calcsize(fmt: str) -> int:
    return _struct.calcsize(fmt)


def pack(fmt: str, *values: Any) -> bytes:
    return _struct.pack(fmt, *values)


def pack_into(fmt: str, buffer: bytearray | memoryview, offset: int, *values: Any) -> None:
    _struct.pack_into(fmt, buffer, offset, *values)


def unpack(fmt: str, data: bytes | bytearray | memoryview) -> tuple[Any, ...]:
    return _struct.unpack(fmt, data)


def unpack_from(fmt: str, data: bytes | bytearray | memoryview, offset: int = 0) -> tuple[Any, ...]:
    return _struct.unpack_from(fmt, data, offset)
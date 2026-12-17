import binascii as _binascii

def hexlify(data: bytes | bytearray | memoryview, sep: str | bytes | None = None) -> bytes:
    if sep is None:
        return _binascii.hexlify(data)
    return _binascii.hexlify(data, sep)


def unhexlify(data: str | bytes | bytearray) -> bytes:
    return _binascii.unhexlify(data)


def b2a_base64(data: bytes | bytearray | memoryview, *, newline: bool = True) -> bytes:
    return _binascii.b2a_base64(data, newline=newline)


def a2b_base64(data: str | bytes | bytearray) -> bytes:
    return _binascii.a2b_base64(data)


def crc32(data: bytes | bytearray | memoryview, value: int = 0) -> int:
    return _binascii.crc32(data, value)
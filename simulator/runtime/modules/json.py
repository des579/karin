import json as _json
from typing import Any, IO

# TODO: change IO to IOStream after it is implemented

def dumps(obj: Any, separators: tuple[str, str] | None = None) -> str:
    return _json.dumps(obj, separators=separators)


def dump(obj: Any, stream: IO[str], separators: tuple[str, str] | None = None) -> None:
    _json.dump(obj, stream, separators=separators)


def loads(s: str | bytes | bytearray) -> Any:
    return _json.loads(s)


def load(stream: IO[str] | IO[bytes]) -> Any:
    return _json.load(stream)

### TODO:
class _Const:
    def __init__(self, value: object) -> None:
        self._value: object = value

    pass # _Const

def const(value: object) -> object:
    return value


_current_opt_level: int = 0
def opt_level(level: int|None=None) -> int|None:
    global _current_opt_level
    if level is None:
        return _current_opt_level

    _current_opt_level = level
    return None

# pretty much the whole function
# TODO
def alloc_emergency_exception_buf(size: int) -> None:
    print("alloc emergency exception buf does not work inside the emulator")

# pretty much the whole function
# TODO
def mem_info(verbose: bool|None=None) -> None:
    print("mem info does not work inside the emulator")

# TODO
def qstr_info(verbose: bool|None=None) -> None:
    print("qstr info does not work inside the emulator")

# TODO
def stack_use() -> int:
    print("stack use does not work inside the emulator")
    return 0

# TODO
def heap_lock() -> None:
    print("heap lock does not work inside the emulator")
    pass
def heap_unlock() -> None:
    print("heap unlock does not work inside the emulator")
    pass

# TODO
def kbd_intr(chr: str) -> None:
    print("kbd intr does not work inside the emulator")
    pass

def schedule(func, arg: object) -> None:
    print("schedule does not work inside the emulator")
    pass


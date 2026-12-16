import runpy
import sys

from types import ModuleType
from runtime.bootstrap import prepare_modules

def main() -> None:
    # run firmware/boot.py
    modules: dict[str, ModuleType] = prepare_modules()

    try:
        sys.modules = modules
        runpy.run_path("firmware/main.py")
    except Exception as e:
        print(e)

    # run firmware/main.py
    pass # main

if __name__ == "__main__":
    main()

    pass # if
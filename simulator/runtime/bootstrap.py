from importlib._bootstrap import ModuleSpec
from importlib.util import spec_from_file_location, module_from_spec

from types import ModuleType

def prepare_modules() -> dict[str, ModuleType]:
    """
    prepares fake libraries into sys.modules

    returns:
        dict[str, ModuleType], a name of a module and a corresponding to it ModuleType
    """
    modules: dict[str, ModuleType] = {}
    modules_names_list: list[str] = ["asyncio", "binascii", "bluetooth", "cryptolib", "json", "machine", "micropython", "network", "struct", "time"]
    modules_path: str = "simulator/runtime/modules/"

    # specs
    modules_spec_list: list[ModuleSpec]
    modules_list: list[ModuleType]
    for m in modules_names_list:
        module_spec: ModuleSpec = spec_from_file_location(m, modules_path + m + ".py")
        module: ModuleType = module_from_spec(module_spec)

        module_spec.loader.exec_module(module)

        modules[m] = module
        pass # for

    return modules



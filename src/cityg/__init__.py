"""Compatibility imports for programs written before the UrbanWeaver rename."""

from importlib import import_module
from importlib.abc import Loader, MetaPathFinder
from importlib.util import find_spec, spec_from_loader
import sys

from urbanweaver import *
from urbanweaver import __all__, __version__


class _LegacyModules(MetaPathFinder, Loader):
    """Resolve old module names to the same modules and classes as the new API."""

    def find_spec(self, fullname, path=None, target=None):
        if not fullname.startswith("cityg.") or fullname == "cityg.__main__":
            return None
        current = find_spec("urbanweaver" + fullname[5:])
        if current is None:
            return None
        return spec_from_loader(fullname, self, is_package=current.submodule_search_locations is not None)

    def create_module(self, spec):
        return None

    def exec_module(self, module):
        name = module.__name__
        sys.modules[name] = import_module("urbanweaver" + name[5:])

    def get_code(self, fullname):
        # runpy uses this hook for invocations such as python -m cityg.cli.
        current = find_spec("urbanweaver" + fullname[5:])
        return current.loader.get_code(current.name)


sys.meta_path.insert(0, _LegacyModules())

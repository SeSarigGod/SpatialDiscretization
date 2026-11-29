__all__ = ["type_aliases", "utils", "vectors.py"]


def __getattr__(attr):
    if attr in __all__:
        from importlib import import_module
        return import_module("utils." + attr)

    raise AttributeError(f"submodule 'utils' has no attribute {attr!r}")


def __dir__():
    return sorted(set(globals()).union(__all__))

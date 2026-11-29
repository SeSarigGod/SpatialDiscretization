__all__ = ["octal_node.py", "octal_tree.py"]


def __getattr__(attr):
    if attr in __all__:
        from importlib import import_module
        return import_module("trees." + attr)

    raise AttributeError(f"submodule 'trees' has no attribute {attr!r}")


def __dir__():
    return sorted(set(globals()).union(__all__))

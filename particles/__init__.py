__all__ = ["particle.py", "physics.py"]


def __getattr__(attr):
    if attr in __all__:
        from importlib import import_module
        return import_module("particles." + attr)

    raise AttributeError(f"submodule 'particles' has no attribute {attr!r}")


def __dir__():
    return sorted(set(globals()).union(__all__))

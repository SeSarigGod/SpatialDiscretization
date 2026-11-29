__all__ = ["particles", "trees", "utils"]


def __getattr__(attr):
    if attr in __all__:
        from importlib import import_module
        return import_module("SpatialDiscretization." + attr)

    raise AttributeError(f"module 'SpatialDiscretization' has no attribute {attr!r}")


def __dir__():
    return sorted(set(globals()).union(__all__))

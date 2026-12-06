from importlib import metadata

try:
    __version__ = metadata.version("lineas")
except metadata.PackageNotFoundError:
    pass

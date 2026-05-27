"""winreg no-op stub for Linux.

Returns empty results rather than raising, because CPython's mimetypes
module probes HKEY_CLASSES_ROOT at openpyxl import time and does NOT wrap
the outer OpenKey() call in a try/except in Python 3.12.
"""
HKEY_CLASSES_ROOT = 0
HKEY_CURRENT_USER = 1
HKEY_LOCAL_MACHINE = 2
HKEY_USERS = 3
HKEY_CURRENT_CONFIG = 5
KEY_READ = 0
KEY_ALL_ACCESS = 0
KEY_WOW64_32KEY = 0
KEY_WOW64_64KEY = 0
REG_SZ = 1
REG_DWORD = 4


class _RegHandle:
    """Empty registry key: enumerates to nothing."""
    def Close(self): pass
    def __enter__(self): return self
    def __exit__(self, *a): return False


def OpenKey(*a, **kw):
    """Return an empty handle so callers iterate to no sub-keys instead of crashing."""
    return _RegHandle()


def OpenKeyEx(*a, **kw):
    return _RegHandle()


def QueryValueEx(*a, **kw):
    raise FileNotFoundError("winreg stub: value not found")


def QueryValue(*a, **kw):
    raise FileNotFoundError("winreg stub: value not found")


def CloseKey(*a, **kw):
    pass


def EnumKey(*a, **kw):
    raise OSError(22, "winreg stub: no more entries")


def EnumValue(*a, **kw):
    raise OSError(22, "winreg stub: no more entries")


def ConnectRegistry(*a, **kw):
    return _RegHandle()

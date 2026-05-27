"""PyInstaller stub: make the bundle's __main__.pyc believe it's running from EMFAC.exe."""
import sys, os
sys.frozen = True
sys._MEIPASS = "/opt/emfac/data"
sys.dont_write_bytecode = True
# Lower PEP 552 hash-pyc strictness — we don't ship source files.
os.environ.setdefault("PYTHONDONTWRITEBYTECODE", "1")

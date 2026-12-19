"""Open source credits shown in the installer's About dialog.

Two builds, two lists: the Command Deck application (buildexe.py, Nuitka) and
this installer (PySide6). Each licence was read from the package's own
metadata in the build environment.
"""

from __future__ import annotations

_PRODUCT_CREDITS = (
    "Python - PSF Licence",
    "FastAPI - MIT",
    "Starlette - BSD-3-Clause",
    "Pydantic - MIT",
    "Uvicorn - BSD-3-Clause",
    "pystray - LGPL-3.0",
    "Pillow - MIT-CMU",
    "pywin32 - PSF Licence",
    "React and React DOM - MIT",
    "Nuitka - AGPL-3.0 with the Runtime Library Exception (packaging)",
)

_INSTALLER_CREDITS = ("PySide6 (Qt for Python) - LGPL-3.0",)

OPEN_SOURCE_CREDITS = (
    "Open source credits\n\nCommand Deck is built with:\n"
    + "\n".join(_PRODUCT_CREDITS)
    + "\n\nThis installer is built with:\n"
    + "\n".join(_INSTALLER_CREDITS)
)

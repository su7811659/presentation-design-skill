"""Installation guidance shared by the optional Python adapters."""

from contextlib import contextmanager

INSTALL = "python3 -m pip install 'python-pptx>=1,<2' 'Pillow>=10' 'PyMuPDF>=1.23'"


@contextmanager
def optional_import(package):
    """Limit error translation to the import itself, never the rendering code."""
    try:
        yield
    except ImportError as error:
        raise SystemExit(
            f"Cannot load {package} ({error}). Install the optional adapters with\n"
            f"  {INSTALL}\nSee references/production.md for setup."
        ) from None

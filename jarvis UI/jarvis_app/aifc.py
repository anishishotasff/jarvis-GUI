"""Compatibility shim for missing `aifc` module on some Python builds (e.g., 3.13).
This provides minimal functionality by delegating to the `wave` module for basic usage
so libraries that `import aifc` can still import successfully.
Note: This is a pragmatic shim — for full AIFC support use a Python build with `aifc`.
"""

import wave

class Error(Exception):
    pass

def open(file, mode='rb'):
    """Open audio file using wave as a fallback for aifc.open
    Returns a Wave_read or Wave_write object compatible for basic reading/writing.
    """
    return wave.open(file, mode)

# Expose common names that some code may check for
AIFC = None

__all__ = ['open', 'Error']

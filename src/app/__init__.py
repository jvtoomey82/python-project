"""app package

Small example package with a `hello()` helper.
"""

__all__ = ["hello"]

__version__ = "0.1.0"


def hello(name: str = "World") -> str:
    """Return a hello string for `name`.

    Args:
        name: name to greet.

    Returns:
        Greeting string.
    """
    return f"Hello, {name}!"

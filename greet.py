"""Simple greeting helpers."""


def greet(name: str) -> str:
    """Return a greeting for ``name``.

    Leading and trailing whitespace is ignored. An empty or whitespace-only
    name falls back to ``"guest"``.
    """
    name = name.strip()
    if not name:
        name = "guest"
    return f"Hello, {name}!"

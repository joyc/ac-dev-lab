"""Simple greeting helpers."""

_GREETING_TEMPLATES = {
    "en": ("Hello, {name}!", "guest"),
    "zh": ("你好，{name}！", "游客"),
}


def greet(name: str, *, locale: str = "en") -> str:
    """Return a greeting for ``name`` in the given ``locale``.

    Leading and trailing whitespace is ignored. An empty or whitespace-only
    name falls back to the locale's guest name. Supported locales are ``"en"``
    and ``"zh"``; any other value raises ``ValueError``.
    """
    try:
        template, guest = _GREETING_TEMPLATES[locale]
    except KeyError:
        raise ValueError(f"Unsupported locale: {locale!r}") from None
    name = name.strip()
    if not name:
        name = guest
    return template.format(name=name)

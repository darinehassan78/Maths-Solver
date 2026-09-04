import re

# Strips LaTeX delimiters/commands before text reaches a TTS engine — the
# same cleanup as frontend/src/lib/speech.ts's toSpeakableText (kept in sync
# by hand; this one runs server-side since Ada's real voice call happens in
# app/api/routes/tutor.py, never in the browser). Spoken verbatim, "$3x+5$"
# reads as garbled symbol-soup rather than "three x plus five".
_REPLACEMENTS: list[tuple[str, str]] = [
    (r"\$\$([^$]+)\$\$", r" \1 "),
    (r"\$([^$]+)\$", r" \1 "),
    (r"\\frac\{([^{}]*)\}\{([^{}]*)\}", r"\1 over \2"),
    (r"\\sqrt\{([^{}]*)\}", r"square root of \1"),
    (r"\\times", "times"),
    (r"\\div", "divided by"),
    (r"\\cdot", "times"),
    (r"\\pi", "pi"),
    (r"\\theta", "theta"),
    (r"[\\{}]", " "),
    (r"\^2\b", " squared"),
    (r"\^3\b", " cubed"),
    (r"\^", " to the power of "),
    (r"_", " sub "),
]


def to_speakable(text: str) -> str:
    result = text
    for pattern, replacement in _REPLACEMENTS:
        result = re.sub(pattern, replacement, result)
    return re.sub(r"\s+", " ", result).strip()

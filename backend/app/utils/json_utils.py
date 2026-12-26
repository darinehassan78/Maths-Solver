import json

# LLMs asked to embed LaTeX (\sqrt, \sin, \pi, \times, ...) inside a JSON
# string very often emit the literal LaTeX backslash without doubling it
# for JSON, which is invalid JSON syntax (\s, \p, \i, \c, ... are not legal
# escapes) and fails json.loads with "Invalid \escape".
#
# The obvious fix — "leave already-valid escapes alone, double up anything
# else" — runs into a genuine ambiguity: \b \f \n \r \t are THEMSELVES
# valid JSON escapes (backspace, form feed, newline, carriage return, tab),
# and every one of those letters also starts common LaTeX commands (\beta,
# \binom, \frac, \forall, \neq, \nabla, \rho, \right, \tan, \theta,
# \times, ...). There is no way to tell "the model meant a literal
# backslash+letter" from "the model meant an actual control character"
# purely from that one character — but the character AFTER it is a strong
# signal: a real LaTeX command continues with more lowercase letters
# (\nabla -> "abla", \tan -> "an", \beta -> "eta"), whereas a genuine
# intentional newline/tab is followed by ordinary prose, which starts a
# new sentence (capital letter), punctuation, digits, or whitespace — not
# a run of lowercase letters immediately continuing a word. So: trust
# \b \f \n \r \t as real control characters UNLESS the very next character
# is a lowercase ASCII letter, in which case treat it as an
# un-double-escaped LaTeX command instead. This resolves both directions
# of the ambiguity seen in practice: "\frac{1}{2}" (needs repair) and a
# genuine "...GDC]\nConsider the graph..." newline before a new sentence
# (must NOT be repaired, or long transcriptions turn into unreadable
# glued-together prose — see git history for the original bug report).
_HEX_DIGITS = set("0123456789abcdefABCDEF")
_LOWERCASE = set("abcdefghijklmnopqrstuvwxyz")


def _is_trusted_escape(text: str, i: int) -> bool:
    """True if text[i] == '\\' starts an escape we should leave untouched."""
    nxt = text[i + 1] if i + 1 < len(text) else ""
    if nxt in ('"', "\\", "/"):
        return True
    if nxt == "u":
        hex_part = text[i + 2 : i + 6]
        return len(hex_part) == 4 and all(c in _HEX_DIGITS for c in hex_part)
    if nxt in ("b", "f", "n", "r", "t"):
        following = text[i + 2] if i + 2 < len(text) else ""
        return following not in _LOWERCASE
    return False


_STRING_CONTROL_ESCAPES = {"\n": "\\n", "\r": "\\r", "\t": "\\t", "\b": "\\b", "\f": "\\f"}


def _repair_json_escapes(text: str) -> str:
    """Turns e.g. `\\sqrt{x}` (invalid: \\s isn't a JSON escape) or
    `\\frac{1}{2}` (valid JSON, but decodes to a form-feed character rather
    than the intended literal text) into `\\\\sqrt{x}` / `\\\\frac{1}{2}`
    (an escaped backslash followed by the literal letters).

    Consumes a trusted escape sequence as an atomic unit (advancing the
    scan past all of it) rather than re-examining its later characters on
    their own — a naive regex with a lookahead does not do this and can
    misfire on the second backslash of an already-valid `\\\\` pair,
    corrupting it into three backslashes (itself invalid). Hence a plain
    linear scan instead of a regex substitution.

    Also tracks whether the scan is currently inside a JSON string (toggled
    on each unescaped `"`) so a *raw* control character a provider emitted
    literally inside a string value (e.g. an actual newline byte instead of
    the two-character `\\n` escape) gets escaped instead of tripping
    `json.loads`'s "Invalid control character" error — seen in practice from
    multi-line worksheet-derived question text round-tripped through an LLM.
    """
    out: list[str] = []
    i, n = 0, len(text)
    in_string = False
    while i < n:
        ch = text[i]
        if ch == "\\" and i + 1 < n:
            if _is_trusted_escape(text, i):
                span = 6 if text[i + 1] == "u" else 2
                out.append(text[i : i + span])
                i += span
                continue
            out.append("\\\\")  # escape the otherwise-ambiguous backslash
            i += 1
            continue
        if ch == '"':
            in_string = not in_string
            out.append(ch)
            i += 1
            continue
        if in_string and ch in _STRING_CONTROL_ESCAPES:
            out.append(_STRING_CONTROL_ESCAPES[ch])
            i += 1
            continue
        out.append(ch)
        i += 1
    return "".join(out)


def parse_partial_json_object(raw_text: str) -> dict | None:
    """Parse the finished part of a JSON object that is still being written
    (for showing Logic's answer live). Cuts the text back to the last complete
    value (just before a `,` or just after a `}`/`]`), closes whatever is still
    open, and parses that, so only fully written fields and steps appear.
    Returns None when nothing complete is there yet.
    """
    start = raw_text.find("{")
    if start == -1:
        return None
    text = _repair_json_escapes(raw_text[start:])
    stack: list[str] = []
    in_string = escaped = False
    best: tuple[int, str] | None = None
    for i, ch in enumerate(text):
        if in_string:
            if escaped:
                escaped = False
            elif ch == "\\":
                escaped = True
            elif ch == '"':
                in_string = False
            continue
        if ch == '"':
            in_string = True
        elif ch in "{[":
            stack.append("}" if ch == "{" else "]")
        elif ch in "}]":
            if stack:
                stack.pop()
            best = (i + 1, "".join(reversed(stack)))
            if not stack:
                break
        elif ch == ",":
            best = (i, "".join(reversed(stack)))
    if best is None:
        return None
    cut, closers = best
    try:
        obj = json.loads(text[:cut] + closers)
    except ValueError:
        return None
    return obj if isinstance(obj, dict) else None


def extract_json_object(raw_text: str) -> dict:
    """Best-effort extraction of a single JSON object from an LLM response
    that may include stray prose or markdown code fences around it, and
    from providers that don't perfectly escape backslashes in embedded
    LaTeX (see `_repair_json_escapes`).
    """
    text = raw_text.strip()
    if text.startswith("```"):
        text = text.strip("`")
        if text.startswith("json"):
            text = text[4:]
    start = text.find("{")
    end = text.rfind("}")
    if start == -1 or end == -1:
        raise ValueError(f"No JSON object found in LLM response: {raw_text[:200]!r}")

    candidate = text[start : end + 1]
    # Always repair, not just on a parse failure: \b \f \n \r \t are
    # themselves valid JSON escapes, so a response using only those
    # LaTeX-colliding letters (no genuinely-invalid escape like \s or \q)
    # would otherwise parse "successfully" on the first try while silently
    # corrupting content into control characters — see module docstring.
    return json.loads(_repair_json_escapes(candidate))

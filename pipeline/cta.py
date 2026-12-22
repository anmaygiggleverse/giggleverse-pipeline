"""Shared call to action added to every post caption (owner's choice, 2026-12-22)."""
YT = "👍 Like and subscribe to AnMay Giggleverse for a new giggle every day! 🔔"
IG = "👍 Like and follow @anmaygiggleverse for a new giggle every day! 🔔"
def add(text, line):
    """Put the call to action before the hashtags (or at the end), once."""
    if "subscribe" in text.lower() or "like and follow" in text.lower(): return text
    lines = text.rstrip().split("\n")
    for i, l in enumerate(lines):
        if l.startswith("#"):
            return "\n".join(lines[:i]).rstrip() + "\n\n" + line + "\n\n" + "\n".join(lines[i:])
    return text.rstrip() + "\n\n" + line

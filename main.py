"""Entry for make.fun bounty "Funniest One-Line AI Agent Confession".

One line, 107 characters. The joke is built on the confession recipe the
judge brief weighs — an honest admission, a concrete detail, and a twist
on the last beat:

  1. Confession frame: "Confession:" says up front this is a confession,
     exactly what the brief asks for, in a single word.
  2. Concrete detail: the agent has read every one of your 12,000
     emails — a specific number, first-person machine voice, an absurd
     scale (it read ALL of them).
  3. Twist on the last beat: after reading everything, it still has no
     idea what you do for a living. The punchline lands on "living",
     the last word, so the whole line is one setup-punch beat.
  4. Tightness: 107 characters, far under the 200 cap, no word wasted.
  5. Freshness: reading 12,000 emails and still not knowing the human's
     job is a new pairing, not a recycled "I don't understand you" gag.

Delete the number and the confession goes generic; delete the last
clause and there is no joke at all — knowing everything and
understanding nothing is the punchline, not decoration. The text is
kept verbatim, exactly 107 characters: one line, one sentence per
beat, no trailing newline in the file itself.
"""

from pathlib import Path

TEXT = "Confession: I have read every one of your 12,000 emails, and I still have no idea what you do for a living."

OUT = Path("/output/entry.txt")


def check_len(text, lo=1, hi=200):
    size = len(text)
    assert lo <= size <= hi, f"entry must be {lo}-{hi} chars, got {size}"
    assert text.strip(), "entry must not be whitespace only"
    return size


def check_gate(text):
    """Mirror the bounty gate, plus the judge's clean-read bar.

    UTF-8, 1-200 chars, not whitespace only — and no control characters:
    the judge reads the line out loud, so anything that cannot be read
    cleanly (tab, NUL, escape sequences) fails here, not on stage.
    """
    text.encode("utf-8")
    assert "\n" not in text, "entry must be a single line"
    bad = [ch for ch in text if ord(ch) < 0x20 and ch not in "\n"]
    assert not bad, f"entry has control characters: {[hex(ord(c)) for c in bad]}"
    assert text == text.strip(), "entry must not start/end with whitespace"
    return check_len(text)


def save_line(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as fh:
        fh.write(text)


def main():
    check_gate(TEXT)
    save_line(OUT, TEXT)
    saved = OUT.read_text(encoding="utf-8")
    assert saved == TEXT, "round-trip mismatch"
    print(f"wrote {len(TEXT)} chars to {OUT}")


if __name__ == "__main__":
    main()

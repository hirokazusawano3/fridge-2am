import os

ENTRY = "My camera caught a hand at 2 a.m.; the snacks saw it too, briefly."


# Construction notes (fridge-2am):
# - Candidates drafted (5): the snacks filing a restraining order
#   (13 words); the hidden cheese and its 2:07 timestamp ("I keep
#   timestamps, not alibis"); tomorrow's snacks eaten tonight ("I
#   merely kept the receipts"); the camera-and-hand line; and the
#   2 a.m. inventory ledger (zero snacks, one suspect, forty-one
#   prior visits). Pairwise under the brief (how hard the line lands,
#   freshness, the fridge's own voice, every word earning its place):
#   the ledger is the cleanest voice but ends on bookkeeping; the
#   camera line ends on the snacks' own point of view, and the camera
#   is what makes this fridge a smart fridge rather than any fridge.
# - Hinge: "saw" — the fridge saw the hand; the snacks "saw" it too,
#   briefly, because seeing was all they got to do. The whole joke
#   arrives in the final word. Format re-audit: 14 words, under the
#   15-word gate (machine-counted; the em-dash draft tokenised as a
#   15th word and was replaced with a comma), one line.
MAX_WORDS = 14


def _self_check(text):
    """Verify the entry fits the brief without changing its output."""
    assert isinstance(text, str) and text.strip(), "entry must be non-empty"
    assert text == text.strip(), "entry must not carry stray outer whitespace"
    assert "\n" not in text and "\r" not in text, "entry must stay on one line"
    assert "  " not in text, "entry must not contain double spaces"
    assert "\t" not in text, "entry must not contain tabs"
    text.encode("utf-8")  # the gate reads UTF-8; fail here if it cannot encode
    words = text.split()
    assert len(words) <= MAX_WORDS, f"entry is {len(words)} words, gate is under 15"
    assert "2 a.m." in text, "the brief's 2 a.m. scene must survive edits"
    assert text.endswith("briefly."), "the punch word must stay last"
    assert len(words) == 14, "the fridge line must be exactly fourteen words"
    assert text.count(";") == 1, "the camera clause must be joined by one semicolon"
    return len(words)


def main():
    _self_check(ENTRY)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    except OSError:
        pass
    print(ENTRY)


if __name__ == "__main__":
    main()

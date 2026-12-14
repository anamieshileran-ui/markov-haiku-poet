"""04-markov-haiku-poet.py — Python port of the JavaScript haiku generator.

Procedural 5-7-5 syllable haiku generator. Words live in banks tagged with
syllable counts and grammatical roles; lines are built by selecting words
until the exact syllable target is reached.

Run with:  python 20-unique-codes/04-markov-haiku-poet.py
Standard library only (``random``, ``re``).
"""

import random
import re

# Word banks: each entry is a ``(word, syllables)`` pair.
ONE_SYLLABLE = [
    ("the", 1), ("soft", 1), ("cold", 1), ("pale", 1), ("still", 1),
    ("thin", 1), ("bright", 1), ("dark", 1), ("wide", 1), ("old", 1),
    ("new", 1), ("swift", 1), ("moon", 1), ("stars", 1), ("wind", 1),
    ("rain", 1), ("snow", 1), ("sea", 1), ("sky", 1), ("night", 1),
    ("dawn", 1), ("pine", 1), ("lake", 1), ("stone", 1), ("drifts", 1),
    ("falls", 1), ("sings", 1), ("glows", 1), ("waits", 1), ("blooms", 1),
    ("in", 1), ("on", 1), ("and", 1), ("we", 1), ("now", 1),
]
ADJECTIVES = [
    ("silent", 2), ("silver", 2), ("golden", 2), ("gentle", 2),
    ("endless", 2), ("hollow", 2), ("lonely", 2), ("mellow", 2),
    ("ancient", 2), ("restless", 2), ("misty", 2), ("crimson", 2),
    ("azure", 2), ("velvet", 2), ("forgotten", 3), ("eternal", 3),
    ("ephemeral", 4), ("luminescent", 4),
]
NOUNS = [
    ("river", 2), ("meadow", 2), ("harbour", 2), ("lantern", 2),
    ("orchard", 2), ("willow", 2), ("horizon", 3), ("silhouette", 3),
    ("solitude", 3), ("butterfly", 3), ("equinox", 3), ("constellation", 4),
]
VERBS = [
    ("whispers", 2), ("wanders", 2), ("gathers", 2), ("shimmers", 2),
    ("remembers", 3), ("illuminates", 4), ("evaporates", 4),
]
PARTICLES = [
    ("above", 2), ("below", 2), ("beneath", 2), ("without", 2), ("beyond", 2),
]


def build_line(target: int, rng: random.Random) -> str:
    """Build one line with exactly ``target`` syllables.

    Noun phrases (optional adjective + noun) are preferred first, then
    verbs/particles, then one-syllable words close any remaining gap.

    Args:
        target: Exact syllable count for the line.
        rng: Random source (a ``random.Random`` instance).

    Returns:
        The composed line.
    """
    words: list[str] = []
    remaining = target
    guard = 0
    while remaining > 0 and guard < 40:
        guard += 1
        phrase: list[tuple[str, int]] = []
        adj = rng.choice(ADJECTIVES)
        noun = rng.choice(NOUNS)
        if adj[1] + noun[1] <= remaining and rng.random() < 0.45:
            phrase = [adj, noun]
        elif rng.random() < 0.4:
            phrase = [rng.choice(VERBS)]
        elif rng.random() < 0.3:
            phrase = [rng.choice(PARTICLES)]
        else:
            phrase = [rng.choice(ONE_SYLLABLE)]
        for word, syllables in phrase:
            if syllables > remaining:
                break
            words.append(word)
            remaining -= syllables
        if remaining == 0:
            break
        if guard % 4 == 0 and remaining > 0:  # guarantee progress
            words.append(rng.choice(ONE_SYLLABLE)[0])
            remaining -= 1
    while remaining > 0:
        words.append(rng.choice(ONE_SYLLABLE)[0])
        remaining -= 1
    return " ".join(words)


def count_syllables(word: str) -> int:
    """Estimate syllables for an arbitrary word (vowel-group heuristic).

    Args:
        word: Word to count.

    Returns:
        Estimated syllable count (minimum 1).
    """
    cleaned = re.sub(r"[^a-z]", "", word.lower())
    if len(cleaned) <= 3:
        return 1
    cleaned = re.sub(r"e$", "", cleaned)
    groups = re.findall(r"[aeiouy]+", cleaned)
    return max(1, len(groups))


def generate_haiku(rng: random.Random) -> dict:
    """Generate a 5-7-5 haiku.

    Args:
        rng: Random source.

    Returns:
        ``{"lines": [...], "syllables": [5, 7, 5]}``
    """
    counts = [5, 7, 5]
    return {"lines": [build_line(n, rng) for n in counts], "syllables": counts}


def main() -> None:
    """Demo entry point, run when executed as a script."""
    rng = random.Random()
    for i in range(3):
        haiku = generate_haiku(rng)
        print(f"--- Haiku {i + 1} ---")
        for line, count in zip(haiku["lines"], haiku["syllables"]):
            print(f"{line}  ({count})")
        print()
    print('Syllable heuristic check: "silence" =', count_syllables("silence"),
          '| "constellation" =', count_syllables("constellation"))


if __name__ == "__main__":
    main()

# Authoring helper for Phase 6. Generated Kotlin is the runtime source of truth.
# All rows are project-authored development data, not an imported dictionary.
from __future__ import annotations

from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = Path(__file__).resolve().parent
OUT = ROOT / "src" / "main" / "kotlin" / "com" / "myanglish" / "keyboard" / "engine" / "data" / "phase6"

EXISTING = {
    "mingalar", "nay", "kaung", "lar", "par", "kyay", "zu", "myan", "mar",
    "myanmar", "sar", "thwa", "pyaw", "nga", "khin", "byar", "khinbyar", "shin",
    "tal", "kyae", "chey", "bar", "mingala", "thwar", "lae", "tl", "hote",
    "hoteke", "mahote", "mashi", "thu", "doh", "thudoh", "ngadoh", "min", "lu",
    "kale", "aphay", "amay", "meinma", "behmar", "behlo", "belauk", "bale",
    "lote", "thi", "tway", "nain", "pyay", "win", "htwat", "chin", "pay",
    "khaw", "pyit", "aung", "sote", "gyi", "hla", "aye", "taw", "ein", "karr",
    "phone", "yay", "zay", "alote", "pwe", "saroke", "pan", "kyaung", "hsay",
    "myo", "htamin", "athar", "laphet", "noh", "athi", "kyat", "tharr",
    "yangon", "mandalay", "bamar", "ashae", "auk", "nauk", "athet", "htae",
    "lan", "pyi", "akhu", "nayi", "minit", "manay", "ka", "manayka", "manek",
    "manekphyat", "pyan", "tit", "hnit", "thone", "lay", "ngarr", "chauk",
    "kuhnit", "shite", "koe", "naw", "mal", "pi", "ke", "sarr", "ngar", "minn",
    "tamin", "kar", "atharr", "aku", "balo", "ballae", "kyoung",
}

FORBIDDEN = {
    "ma", "ba", "beh", "ko", "la", "a", "i", "u", "e", "o", "be", "ya", "ha",
    "na", "ta", "da", "sa", "pa", "ga", "wa", "ja", "ra", "fa", "za", "le",
    "lo", "li", "ne", "te", "de", "se", "pe", "he", "we", "me", "re", "no",
    "so", "to", "do", "go", "of", "or", "if", "it", "is", "in", "on", "at",
    "an", "as", "my", "she", "you", "the", "and", "for", "but", "not", "can",
    "are", "was", "had", "has", "have", "will", "just", "like", "from", "with",
    "this", "that", "they", "them", "then", "than", "what", "when", "who",
    "how", "why", "all", "any", "out", "our", "new", "now", "get", "got",
    "let", "put", "see", "saw", "come", "came", "make", "made", "take",
    "took", "look", "want", "need", "know", "think", "good", "well", "very",
    "too", "also", "only", "back", "over", "after", "before", "because",
    "about", "into", "more", "most", "some", "such", "two", "ten", "say",
    "day", "man", "sun", "boy", "hi", "bye", "yes", "please", "thanks",
    "hello", "google", "github", "china", "windows", "payment", "chat",
    "love", "help", "school", "house", "water", "food", "time", "year",
    "month", "week", "nice", "work", "play", "give", "today", "friend",
    "shit", "thin", "may", "car", "run", "set", "end", "use", "try", "ask",
    "own", "off", "down", "here", "there", "where", "which", "while", "still",
    "wet", "bay", "bus", "way", "lite", "tone", "ok",
    "japan", "singapore", "youtube", "android", "apple",
    "where", "when", "why", "what", "that", "who",
    "son", "ray", "bone", "blot", "canada", "vietnam", "tennis",
    "doctor", "driver", "radio", "bank", "game", "group",
    "facebook", "instagram", "tiktok", "whatsapp", "zoom", "laptop",
    "tablet", "keyboard", "printer", "file", "folder", "website",
    "menu", "visa", "italy", "spain", "brazil", "turkey", "pakistan",
    "mexico", "africa", "asia", "europe", "college", "manager",
    "english", "haha",
}

BATCH_FILES = [
    ("Phase6BatchA", "conversation / family / questions / core verbs", [
        "greeting", "pronoun", "family", "question", "verb", "adjective", "particle",
    ]),
    ("Phase6BatchB", "nouns / food / drink / shopping / school / work / tech", [
        "noun", "food", "drink", "shopping", "school", "work", "tech",
    ]),
    ("Phase6BatchC", "travel / place / time / number / weather / health / emotion / chat / phrase", [
        "travel", "place", "time", "number", "weather", "health", "emotion", "chat", "phrase",
    ]),
    ("Phase6BatchD", "colors / animals / plants / body / clothing / household extras", [
        "color", "animal", "plant", "body", "clothing", "household",
    ]),
    ("Phase6BatchE", "jobs / finance / social / games / sport / music / hobby / culture", [
        "job", "finance", "social", "game", "sport", "music", "hobby", "culture",
    ]),
    ("Phase6BatchF", "countries / fruit / vegetable / adverb / religion / emergency", [
        "country", "fruit", "vegetable", "adverb", "religion", "emergency",
    ]),
]


def parse_tsv(path: Path) -> list[tuple]:
    rows = []
    for raw in path.read_text(encoding="utf-8").splitlines():
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        parts = line.split("\t")
        if len(parts) < 6:
            raise SystemExit(f"{path.name}: need 6+ columns: {line}")
        if parts[5].strip().lower() == "skip":
            continue
        pattern, myanmar, category, standalone, kind, note = parts[:6]
        canon = parts[6] if len(parts) > 6 else ""
        rows.append((pattern.lower(), myanmar, category, standalone, kind, note, canon))
    return rows


def validate(rows: list[tuple]) -> list[tuple]:
    seen: dict[str, tuple] = {}
    skipped_existing = 0
    for row in rows:
        pattern, myanmar, category, standalone, kind, note, canon = row
        if pattern in EXISTING:
            skipped_existing += 1
            continue
        if pattern in FORBIDDEN:
            raise SystemExit(f"forbidden pattern: {pattern}")
        if len(pattern) < 3 or not pattern.isalpha():
            raise SystemExit(f"bad pattern: {pattern}")
        if standalone not in {"S", "N"} or kind not in {"C", "V"}:
            raise SystemExit(f"bad flags: {pattern}")
        if kind == "V" and not canon:
            raise SystemExit(f"variant missing canon: {pattern}")
        if not any(0x1000 <= ord(ch) <= 0x109F for ch in myanmar):
            raise SystemExit(f"no myanmar script: {pattern} {myanmar!r}")
        if pattern in seen:
            prev = seen[pattern]
            if prev[1] != myanmar or prev[4] != kind:
                raise SystemExit(f"conflicting duplicate: {pattern}")
            continue
        seen[pattern] = row
    print(f"skipped existing overlaps: {skipped_existing}")
    return list(seen.values())


def kotlin_escape(text: str) -> str:
    return text.replace("\\", "\\\\").replace("$", "\\$")


def emit_batch(name: str, comment: str, rows: list[tuple]) -> None:
    lines = [
        "package com.myanglish.keyboard.engine.data.phase6",
        "",
        "import com.myanglish.keyboard.engine.data.Phase6Format",
        "import com.myanglish.keyboard.engine.data.RomanMapping",
        "",
        "/**",
        f" * {comment}.",
        " * Hand-curated Phase 6 development rows. Not an imported dictionary.",
        " */",
        f"internal object {name} {{",
        "    val rows: List<RomanMapping> = Phase6Format.parse(",
        '        """',
    ]
    for pattern, myanmar, category, standalone, kind, note, canon in rows:
        cols = [pattern, myanmar, category, standalone, kind, note]
        if kind == "V":
            cols.append(canon)
        lines.append("        " + "\t".join(kotlin_escape(c) for c in cols))
    lines += [
        '        """',
        "    )",
        "}",
        "",
    ]
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / f"{name}.kt").write_text("\n".join(lines), encoding="utf-8")


def main() -> None:
    raw = []
    for name in (
        "lexicon_phase6.tsv",
        "lexicon_phase6_more.tsv",
        "lexicon_phase6_extra.tsv",
        "lexicon_phase6b_core.tsv",
        "lexicon_phase6b_life.tsv",
        "lexicon_phase6b_world.tsv",
        "lexicon_phase6b_talk.tsv",
    ):
        raw.extend(parse_tsv(SCRIPTS / name))
    rows = validate(raw)
    by_cat: dict[str, list] = {}
    for row in rows:
        by_cat.setdefault(row[2], []).append(row)

    assigned: set[str] = set()
    for name, comment, cats in BATCH_FILES:
        batch = []
        for cat in cats:
            batch.extend(by_cat.get(cat, []))
            assigned.update(by_cat.get(cat, []))
        batch.sort(key=lambda r: (r[2], r[0]))
        emit_batch(name, comment, batch)
        print(f"{name}: {len(batch)}")

    leftover = [r for r in rows if r not in assigned]
    if leftover:
        raise SystemExit(f"uncategorized rows: {[r[0] for r in leftover]}")

    variants = sum(1 for r in rows if r[4] == "V")
    phrases = sum(1 for r in rows if r[2] == "phrase")
    print(f"phase6 unique rows: {len(rows)}")
    print(f"variants: {variants}")
    print(f"phrases: {phrases}")
    print(f"approx total with phase 3/5b: {len(rows) + len(EXISTING)}")


if __name__ == "__main__":
    main()

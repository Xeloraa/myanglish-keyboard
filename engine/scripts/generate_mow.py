# Build a separate MOW-derived mapping layer.
# Existing project-authored rows are never overwritten.
from __future__ import annotations

from collections import Counter
from pathlib import Path

from generate_phase6 import FORBIDDEN, kotlin_escape
from myanglish_romanize import romanize_word

ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = Path(__file__).resolve().parent
THIRD = ROOT / "third_party" / "mow"
OUT = ROOT / "src" / "main" / "kotlin" / "com" / "myanglish" / "keyboard" / "engine" / "data" / "mow"

POS_CATEGORY = {
    "n": "noun",
    "v": "verb",
    "a": "adjective",
    "r": "adverb",
}

MIN_PATTERN = 4

# Transparent-compound review: these lemmas compose from project pieces
# but the split is linguistically wrong or is a place name.
REJECT_LEMMAS = {
    "ဆင်တူ",  # not ဆင်(elephant) + တူ
    "လာအိုစာ",
    "မြောက်အမေရိက",
    "နှင်းကျားသစ်",
    "လေမုန်တိုင်း",  # လေ is not existing `leik`
}


def load_project_rows() -> list[tuple[str, str, str]]:
    rows = []
    for name in (
        "lexicon_phase6.tsv",
        "lexicon_phase6_more.tsv",
        "lexicon_phase6_extra.tsv",
        "lexicon_phase6b_core.tsv",
        "lexicon_phase6b_life.tsv",
        "lexicon_phase6b_world.tsv",
        "lexicon_phase6b_talk.tsv",
    ):
        path = SCRIPTS / name
        for raw in path.read_text(encoding="utf-8").splitlines():
            if not raw or raw.startswith("#") or "\t" not in raw:
                continue
            parts = raw.split("\t")
            if parts[5].strip().lower() == "skip":
                continue
            rows.append((parts[0].lower(), parts[1], parts[4]))
    return rows


def load_mow_lemmas() -> list[tuple[str, str, str]]:
    path = THIRD / "mow-0.1.3-mya_20171005165336.tab"
    lemmas = []
    for raw in path.read_text(encoding="utf-8").splitlines():
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        if "\t" in line:
            parts = line.split("\t")
        else:
            parts = line.split()
        if len(parts) < 3 or parts[1] != "mya:lemma":
            continue
        synset, _, lemma = parts[0], parts[1], parts[2]
        pos = synset.rsplit("-", 1)[-1]
        lemmas.append((synset, pos, lemma))
    return lemmas


def compose_from_project(lemma: str, pieces: list[tuple[str, str]]) -> str | None:
    """Spell a lemma only if it is a concatenation of known project Myanmar pieces."""
    n = len(lemma)
    # index -> (piece_count, pattern)
    best: dict[int, tuple[int, str]] = {0: (0, "")}
    for i in range(n):
        if i not in best:
            continue
        rest = lemma[i:]
        count, prefix = best[i]
        for myanmar, pattern in pieces:
            if rest.startswith(myanmar):
                nxt = i + len(myanmar)
                cand = (count + 1, prefix + pattern)
                prev = best.get(nxt)
                if prev is None or cand < prev:
                    best[nxt] = cand
    hit = best.get(n)
    if hit is None:
        return None
    count, pattern = hit
    if count < 2:
        # A single already-known word is skipped earlier via existing_myanmar.
        return None
    if count > 3:
        return None
    return pattern


def evaluate_romanizer(project: list[tuple[str, str, str]]) -> dict:
    canonical = [(p, m) for p, m, kind in project if kind == "C"]
    exact = 0
    generated = 0
    failed = 0
    mismatches = []
    for pattern, myanmar in canonical:
        got = romanize_word(myanmar)
        if got is None:
            failed += 1
            continue
        generated += 1
        if got == pattern:
            exact += 1
        else:
            mismatches.append((pattern, got, myanmar))
    return {
        "canonical": len(canonical),
        "generated": generated,
        "exact": exact,
        "failed": failed,
        "mismatches": mismatches,
    }


def emit_kotlin(rows: list[tuple]) -> None:
    lines = [
        "package com.myanglish.keyboard.engine.data.mow",
        "",
        "import com.myanglish.keyboard.engine.data.MappingConfidence",
        "import com.myanglish.keyboard.engine.data.MappingSource",
        "import com.myanglish.keyboard.engine.data.Phase6Format",
        "import com.myanglish.keyboard.engine.data.RomanMapping",
        "",
        "/**",
        " * Derived from Myanmar Open Wordnet 0.1.3 (CC BY 4.0).",
        " * Romanization is project-authored user-style Myanglish, not MLCTS.",
        " * Hand-curated project rows are not stored here.",
        " */",
        "internal object MowMappings {",
        "    val rows: List<RomanMapping> = Phase6Format.parse(",
        '        """',
    ]
    for pattern, myanmar, category, note in rows:
        cols = [pattern, myanmar, category, "S", "C", note]
        lines.append("        " + "\t".join(kotlin_escape(c) for c in cols))
    lines += [
        '        """',
        "    ).map { row ->",
        "        row.copy(",
        "            source = MappingSource.MOW,",
        "            confidence = MappingConfidence.NORMAL,",
        "        )",
        "    }",
        "}",
        "",
    ]
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "MowMappings.kt").write_text("\n".join(lines), encoding="utf-8")


def main() -> None:
    project = load_project_rows()
    existing_patterns = {p for p, _, _ in project}
    existing_myanmar = {m for _, m, _ in project}
    pieces = sorted(
        {(m, p) for p, m, kind in project if kind == "C" and m},
        key=lambda item: (-len(item[0]), item[1]),
    )
    report = evaluate_romanizer(project)
    print("romanizer on project canonical rows")
    print("  canonical", report["canonical"])
    print("  generated", report["generated"])
    print("  exact", report["exact"])
    print("  failed", report["failed"])
    if report["generated"]:
        print("  exact_rate", round(report["exact"] / report["generated"], 3))

    rejected: list[str] = []
    accepted: list[tuple] = []
    seen_pattern: dict[str, str] = {}
    seen_lemma: set[str] = set()

    for synset, pos, lemma in load_mow_lemmas():
        if lemma in seen_lemma:
            rejected.append("duplicate-lemma")
            continue
        seen_lemma.add(lemma)
        if lemma in existing_myanmar:
            rejected.append("already-in-project")
            continue
        if lemma in REJECT_LEMMAS:
            rejected.append("reviewed-false-compound")
            continue
        if pos not in POS_CATEGORY:
            rejected.append("unsupported-pos")
            continue
        pattern = compose_from_project(lemma, pieces)
        if pattern is None:
            rejected.append("not-composable-from-project")
            continue
        if len(pattern) < MIN_PATTERN:
            rejected.append("short-token")
            continue
        if pattern in FORBIDDEN:
            rejected.append("english-or-ambiguous")
            continue
        if pattern in existing_patterns:
            rejected.append("pattern-collision")
            continue
        if pattern in seen_pattern and seen_pattern[pattern] != lemma:
            rejected.append("internal-pattern-conflict")
            continue
        if not any(0x1000 <= ord(ch) <= 0x109F for ch in lemma):
            rejected.append("no-myanmar")
            continue
        seen_pattern[pattern] = lemma
        accepted.append((
            pattern,
            lemma,
            POS_CATEGORY[pos],
            f"MOW 0.1.3 {synset}; composed from project Myanglish pieces",
        ))

    accepted.sort(key=lambda r: (r[2], r[0]))
    emit_kotlin(accepted)
    print("mow unique lemmas", len(seen_lemma))
    print("accepted", len(accepted))
    print("rejected", dict(Counter(rejected)))
    print("wrote", OUT / "MowMappings.kt")


if __name__ == "__main__":
    main()

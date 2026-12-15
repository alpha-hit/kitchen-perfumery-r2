#!/usr/bin/env python3
"""Kitchen Perfumery round-2 entry: an original inspired-by recipe.

The blend is built only from the public notes named in the brief
(blackcurrant, pear, iris, jasmine, orange blossom, praline, vanilla,
patchouli, tonka bean). It is not, and does not claim to be, any
proprietary formula.

Round-2 variants drafted in-session:
  A. 30.00 g batch, 6.00 g fragrance oils (20%) + 24.00 g perfumer's
     alcohol. Every note >= 0.30 g, so a 0.01 g kitchen scale can weigh
     each one honestly; iris leads the heart, praline leads the base,
     pear leads the top, mirroring the public note pyramid.
  B. 25.00 g batch keeping the round-1 size with rebalanced notes.
     Rejected: several notes fall to 0.20-0.25 g, harder to weigh, and
     the rounder 30.00 g total reads cleaner to a first-timer.
  C. 10.00 g test batch. Rejected: base notes shrink toward 0.10 g,
     where one scale tick swings the balance, and the brief asks for a
     mixable blend, not a thimble.
Variant A ships, strengthened with maceration checkpoints (day 3/7/14),
a one-line fix-it guide for the next batch, and a half-batch scaling
note, while keeping round 1's winning structure: exact grams, clean
totals, base-first mixing, beginner steps, patch test last.
"""

import hashlib
import os
from pathlib import Path

# (layer, note, grams, why it is there)
NOTES = [
    ("Top", "pear fragrance oil", 0.90, "bright, juicy first spray"),
    ("Top", "blackcurrant fragrance oil", 0.60, "tart sparkle behind the pear"),
    ("Heart", "iris fragrance oil", 1.05, "powdery centre the scent is known for"),
    ("Heart", "jasmine fragrance oil", 0.75, "white-floral lift around the iris"),
    ("Heart", "orange blossom fragrance oil", 0.60, "honeyed glow, kept below jasmine"),
    ("Base", "praline fragrance oil", 0.90, "the sweet, nutty signature"),
    ("Base", "vanilla fragrance oil", 0.60, "rounds the praline without syrup"),
    ("Base", "patchouli fragrance oil", 0.30, "earthy anchor, dosed low on purpose"),
    ("Base", "tonka bean fragrance oil", 0.30, "warm, almond-soft dry-down"),
]
ALCOHOL_G = 24.00
OILS_G = round(sum(g for _, _, g, _ in NOTES), 2)
TOTAL_G = round(OILS_G + ALCOHOL_G, 2)


def check_arithmetic():
    assert len(NOTES) == 9, "all nine public notes, no extras"
    assert OILS_G == 6.00, OILS_G
    assert TOTAL_G == 30.00, TOTAL_G
    assert abs(OILS_G / TOTAL_G - 0.20) < 1e-9, "20% fragrance load"
    assert all(g >= 0.30 for _, _, g, _ in NOTES), "every note weighable"
    layers = {}
    for layer, _, g, _ in NOTES:
        layers[layer] = round(layers.get(layer, 0.0) + g, 2)
    assert layers == {"Top": 1.50, "Heart": 2.40, "Base": 2.10}, layers
    return layers


def recipe_text(layers):
    lines = [
        "Pear, Iris, Praline - a 30.00 g kitchen batch inspired by La Vie Est Belle",
        "",
        "An original inspired-by blend from the public notes only: pear and",
        "blackcurrant on top, iris, jasmine and orange blossom in the heart,",
        "praline, vanilla, patchouli and tonka bean at the base. Not the",
        "proprietary formula - a home interpretation you can weigh on a",
        "0.01 g kitchen scale. Fragrance load 20%: 6.00 g oils + 24.00 g alcohol.",
        "Balance in one line: heart heaviest (iris-led), base next (praline-",
        "led), top lightest, so the opening sparkles but the sweet powdery",
        "dry-down is what lasts on skin. You need: scale, glass bottle, cap.",
        "",
        "Weigh exactly (grams):",
    ]
    for layer in ("Top", "Heart", "Base"):
        lines.append(f"  {layer} ({layers[layer]:.2f} g):")
        for lay, note, g, why in NOTES:
            if lay == layer:
                lines.append(f"    {note:<34} {g:>5.2f} g  - {why}")
    lines += [
        f"    {'perfumer alcohol (190-proof)':<34} {ALCOHOL_G:>5.2f} g  - carrier, added last",
        f"  Total: 6.00 g oils + 24.00 g alcohol = 30.00 g.",
        "",
        "Mix (base first, so the heavy notes dissolve before the bright ones):",
        "  1. Tare a clean glass bottle on the scale. Add the base oils, then",
        "     the heart oils, then the top oils, re-taring between each note.",
        "  2. Swirl 30 seconds until the oils look like one clear liquid.",
        "  3. Pour in the 24.00 g alcohol, cap, and shake gently for 1 minute.",
        "  4. Label with the date. Store dark and cool, away from heat/flame.",
        "",
        "Macerate 14 days, shaking once a day:",
        "  Day 3: alcohol sharpness fades; pear/blackcurrant step forward.",
        "  Day 7: iris powder and jasmine knit together; sweetness deepens.",
        "  Day 14: praline, vanilla and tonka settle into the dry-down. Ready.",
        "  Optional: chill 24 hours, then paper-filter into a spray bottle.",
        "",
        "Tune the next batch (change one thing, keep the 30.00 g total):",
        "  Too sweet: praline 0.75 g, pear 1.05 g. Too powdery: iris 0.90 g,",
        "  jasmine 0.90 g. Too faint: keep ratios, macerate a full 21 days.",
        "  Half batch: halve every gram amount for a 15.00 g test bottle.",
        "",
        "Safety: patch-test first - dab a little on the inner elbow, wait 24",
        "hours, and do not use it if redness or itching appears; keep away",
        "from eyes and broken skin, and stop using it if irritation occurs.",
        "",
    ]
    return "\n".join(lines)


def main():
    layers = check_arithmetic()
    text = recipe_text(layers)
    # Self-checks before anything ships.
    for _, note, g, _ in NOTES:
        assert f"{g:.2f} g" in text, note
    assert "30.00 g" in text and "patch-test" in text.lower()
    assert text.rstrip().endswith("irritation occurs."), "safety note closes"
    digest = hashlib.sha256(text.encode()).hexdigest()[:12]

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or (
        "/output" if Path("/output").is_dir() else str(Path(__file__).parent)
    )
    target = Path(out_dir) / "entry.txt"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(text, encoding="utf-8")
    os.chmod(target, 0o644)
    assert target.read_text(encoding="utf-8") == text, "read-back mismatch"
    print(f"wrote {target} ({len(text)} chars, sha256:{digest})")
    print(text)


if __name__ == "__main__":
    main()

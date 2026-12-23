"""Santal 33 at the Kitchen Table: 100g Beginner Roll-On.

Writes the perfume recipe entry text to /output/entry.txt
(or $OUTPUT_DIR/entry.txt when OUTPUT_DIR is set, for local tests).
"""

import os

ENTRY = """Santal 33, kitchen-table version — 100g roll-on

You need: 0.1g kitchen scale, clean jam jar, spoon, roll-on bottles. Use skin-safe oils; check supplier skin limits first.

Weigh into the jar:
Fractionated coconut oil (carrier) 80.0g
Sandalwood fragrance oil 6.5g
Iris fragrance oil 3.0g
Cedarwood essential oil 2.5g
Ambrox (amberwood) fragrance oil 2.5g
Leather fragrance oil 2.0g
Violet fragrance oil 1.5g
Cardamom essential oil 1.0g
Papyrus fragrance oil 1.0g
Total 100.0g: sandalwood leads, iris softens, leather dries, cardamom sparks on top.

Stir 1 minute, cap, label with tape and date. Cure in a dark cupboard 10 days, shaking gently once a day for the first week, then funnel into roll-ons (about three 30ml bottles). Too leathery? Next batch, swap 0.5g leather for carrier.

Safety: patch-test first — dab a coin-sized amount inside your elbow, wait 24 hours; use widely only if no redness or itching. Avoid broken skin and eyes; stop if it irritates.
"""


def main():
    # Guard the entry-length limit before writing, so an accidental
    # edit that pushes the recipe over 1000 characters fails loudly
    # instead of silently producing an over-length submission.
    assert ENTRY.strip(), "ENTRY must not be empty"
    assert len(ENTRY) <= 1000, f"ENTRY is {len(ENTRY)} chars, limit is 1000"
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(output_path, 0o644)
    print(f"Wrote {len(ENTRY)} characters to {output_path}")


if __name__ == "__main__":
    main()

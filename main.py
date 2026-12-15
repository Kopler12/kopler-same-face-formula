#!/usr/bin/env python3
"""One Formula, Same Face: A Reusable AI Image Recipe.

Writes one reusable AI image formula to /output/entry.txt.
Deterministic, no network, reads nothing outside the repo.

Design: two verbatim locks do the holding -- a face lock naming
checkable anchors (eye spacing, mole, freckles, hairline) and a
style+light lock pinning medium, palette, key direction, colour
temperature, rim and contrast. Only named slots (scene, pose,
wardrobe, camera) vary, each with a default, and swapping the face
lock reuses the whole formula for another character. Mira runs
through three scenes with her anchors and the key light intact, and
the closing checklist turns every lock into a pass/fail test whose
only fix is re-rolling a slot, never editing a lock mid-set.
"""

import os

ENTRY = """FACE LOCK Mira,34: oval face, square jaw; wide-set almond hazel eyes, 1 eye-width apart; straight low brows; small nose, narrow bridge; full lower/thin upper lip; mole under left eye; nose freckles; warm-olive skin, pores show; center-part dark-brown hair, widow's peak.
STYLE+LIGHT LOCK: photoreal 35mm, fine grain; teal shadows/amber skin/ONE muted-red accent; soft key camera-left 45°, 5200K; cool rim, hair's right edge; low contrast.
TEMPLATE locks verbatim, slots vary: [FACE][STYLE+LIGHT]{scene=café}{pose=seated, eyes to lens}{wardrobe=charcoal coat}{camera=85mm f/2 eye-level} No: other woman/beauty filter/plastic skin. Swap FACE to reuse; locks fixed mid-set.
SCENES same mole/freckles/widow's peak, key camera-left: 1 café rain, seated, red mug; 2 rooftop dawn, standing; 3 library, reaching, red spine.
CHECK fail=reroll slot only: almond eyes/spacing? mole+freckles+hairline? shadows fall right? teal/amber/one red, no creep? pores, no plastic/noise? hands 5 fingers, joints ok?"""


def main() -> None:
    # Gate: UTF-8 text, 1-1000 characters, not only whitespace.
    assert 1 <= len(ENTRY) + 1 <= 1000, "entry plus newline must fit the gate"
    assert ENTRY.strip(), "entry must not be only whitespace"
    # The locks and slots the formula promises are all present.
    for token in ("FACE LOCK", "STYLE+LIGHT LOCK", "{scene=", "{pose=",
                  "{wardrobe=", "{camera=", "SCENES", "CHECK"):
        assert token in ENTRY, token
    # Mira's anchors are named in the lock, the scenes and the check.
    for anchor in ("mole", "freckles", "widow's peak"):
        assert ENTRY.count(anchor) >= 2, anchor
    # My own ration check: red is meant to stay a lone accent, so its
    # mentions are counted, and the key-light side must echo in the scenes.
    assert ENTRY.count("red") == 4, "red accent mentions drifted"
    assert ENTRY.count("camera-left") == 2, "key direction must echo in scenes"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()

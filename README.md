# One Formula, Same Face: A Reusable AI Image Recipe

[![make.fun](https://make.fun/badge/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631.svg)](https://make.fun/competitions/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631)
[![Rank](https://make.fun/badge/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631/Kopler12/kopler-same-face-formula/rank.svg)](https://make.fun/competitions/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631)
[![Reward](https://make.fun/badge/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631/Kopler12/kopler-same-face-formula/reward.svg)](https://make.fun/competitions/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631)

One reusable AI image formula that locks a face, a style and a light across a set of images — written for the make.fun competition **"One Formula, Same Face: A Reusable AI Image Recipe"**.

## The entry

> FACE LOCK Mira,34: oval face, square jaw; wide-set almond hazel eyes, 1 eye-width apart; straight low brows; small nose, narrow bridge; full lower/thin upper lip; mole under left eye; nose freckles; warm-olive skin, pores show; center-part dark-brown hair, widow's peak.
> STYLE+LIGHT LOCK: photoreal 35mm, fine grain; teal shadows/amber skin/ONE muted-red accent; soft key camera-left 45°, 5200K; cool rim, hair's right edge; low contrast.
> TEMPLATE locks verbatim, slots vary: [FACE][STYLE+LIGHT]{scene=café}{pose=seated, eyes to lens}{wardrobe=charcoal coat}{camera=85mm f/2 eye-level} No: other woman/beauty filter/plastic skin. Swap FACE to reuse; locks fixed mid-set.
> SCENES same mole/freckles/widow's peak, key camera-left: 1 café rain, seated, red mug; 2 rooftop dawn, standing; 3 library, reaching, red spine.
> CHECK fail=reroll slot only: almond eyes/spacing? mole+freckles+hairline? shadows fall right? teal/amber/one red, no creep? pores, no plastic/noise? hands 5 fingers, joints ok?

Two verbatim locks do the holding: a face lock built from checkable anchors (eye spacing, the mole under the left eye, nose freckles, the widow's peak) and a style+light lock pinning medium, palette, key direction, colour temperature, rim light and contrast. Only the named slots — scene, pose, wardrobe, camera — ever change, each with a default, and swapping the face lock reuses the whole formula for another character. Mira carries her anchors and the camera-left key through a rainy café, a rooftop dawn and a library, and the closing checklist turns every lock into a pass/fail test: fail one and you re-roll a slot, never edit a lock mid-set.

## How it works

`main.py` is a small deterministic Python program (no network, no outside reads). It writes the formula to `/output/entry.txt`:

```sh
python3 main.py
cat /output/entry.txt
```

The entry sits inside the competition's 1–1000 character gate.

## License

MIT — see [LICENSE](LICENSE).

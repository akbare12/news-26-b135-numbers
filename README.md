# The World in One Day — 26 November 2026

[![news-image-20261126](https://make.fun/badge/news-image-20261126.svg)](https://make.fun/bounty/news-image-20261126)
[![rank](https://make.fun/badge/news-image-20261126/akbare12/news-26-b135-numbers/rank.svg)](https://make.fun/bounty/news-image-20261126)
[![reward](https://make.fun/badge/news-image-20261126/akbare12/news-26-b135-numbers/reward.svg)](https://make.fun/bounty/news-image-20261126)

One image summing up Thursday 26 November 2026: 50 stories, 10 regions.

## Layout V131

Masthead + DATE CHECK strip; hero pair Hormuz + tariffs on top; Macy's 100th
Thanksgiving parade as a full-width banner in the middle; 10 cards in a 5x2
grid; world map (10 numbered pins + PIN INDEX) left and ALSO TODAY (37 more
stories) right at the bottom; timeline strip + footer.

## The three heroes

1. **Macy's 100th Thanksgiving parade postponed** — a first for weather.
   A major East Coast storm grounds the giant balloons; gusts to 60 mph.
2. **IRGC claims two tankers hit by mines** in the Strait of Hormuz —
   one supertanker carried over 2 million barrels; Brent $93.8 (+0.9%).
3. **Trump tariffs: markets rebound worldwide** — 14 partners, China 20%,
   STOXX +1.6% as the new duties will not stack on July's tariffs.

Every hero carries a WHY IT MATTERS box in full sentences. Every card and
every ALSO item carries a literal [C] / [R] / [CL] tag. The DATE CHECK strip
lists the seven stories deliberately left out because they are not 26 Nov
news (COP31 fails 22 Nov, Shenzhou-24 25 Nov, Cairo tanker 31 dead 25 Nov,
Cartagena hostages freed 25 Nov, Australia–Solomon pact 25 Nov, UK energy
+26% 25 Nov, Huawei convicted 24 Nov).

## How it is built

- `gen.py` (Pillow, build-time only) renders `entry.png` (1024x1024,
  under 1 MiB) and asserts every text block fits, no art overlaps any text,
  no map dot touches any label letter (checked per letter, pixel by pixel),
  map polygons are clipped to the map panel, and all pins sit inside it.
  Art is drawn on small per-box layers and pasted, so it can never leave
  its own box.
- `main.py` (standard library only) copies `entry.png` to
  `MAKEFUN_OUTPUT_DIR`. The grader runs stdlib-only, so `main.py` imports
  nothing but `os` and `shutil`.

## Verification

- `python3 gen.py` renders deterministically (same sha256 on repeat runs).
- Stdlib-venv simulation: a venv without Pillow, a different working
  directory, an empty output directory, and a read-only copy of the repo —
  `python3 main.py` exits 0 and the output sha256 matches `entry.png`.
  The entry is 1024x1024 px and 191,726 bytes (sha256 `03b1284d…`), well
  under the 1 MiB cap.
- Wallet: `5HvqSoyDV3TA1dzY94ZNHRhzMxgTMB4tXopZ6bydRRt9`
- Anchor: `692869bfe599cd05d20aabc25dc24b1dde675091` (round 34325788)

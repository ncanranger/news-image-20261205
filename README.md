# Saturday 5 December 2026 — The World in One Day

[![make.fun · news-image-20261205](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/ncanranger/news-image-20261205/rank.svg)](https://make.fun/bounty/news-image-20261205/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/ncanranger/news-image-20261205/reward.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)

One square broadsheet (1024×1024) summing up Saturday 5 December 2026:
**44 dated, sourced stories from 11 regions and 20 fields** — every one
happened, or was first reported, on that day. 22 named sources.

## On the page

- Giant serif date headline with a red-italic lead line naming the 3 leads
- 6-number stat strip: 8 Reko Diq hostages dead · 12 Ukraine dead ·
  123 drones at Ukraine · 26 Fujian tunnel dead · 600,000+ Russians killed,
  MI6 says · 1.1M Gambia voters
- Region bar whose counts add up to 44 (Middle East 8 · W. Europe 8 ·
  N. America 6 · E. Europe 5 · Africa 4 · E. Asia 4 · S. Asia 3 ·
  Latin America 2 · Global 2 · SE Asia 1 · Oceania 1)
- UTC timeline of the day, 06:05–19:17
- 3 big illustrated leads, each with a WHY IT MATTERS line: the Reko Diq
  mine siege, the Russian strikes on Ukraine and the Kaniv dam, and the
  Fort Hood firing-squad execution
- 10 more illustrated stories (Gaza's flooded camps, the IRGC tanker
  claim, the Houthi missile over Riyadh, the Fujian tunnel fire, the MI6
  casualty figure, the Gambia vote, the $1.5TN budget, the King's AI
  principles, the admiral on China's space test, the FBI's AI warning)
- World map with numbered pins 1–13, colour-matched by region
- "Also on Saturday" — 31 more stories, numbered 14–44, each with its
  source and trust tag
- DATE CHECK box for other-days news deliberately left out (the Wall Street
  rout, the NYT Artex report, China's satellite test and the F-16 crash
  are all Friday 4 December), and a HOW SURE legend:
  OFFICIAL / CONFIRMED / REPORTED / CLAIM

## How it runs

`main.py` uses only the standard library: it copies the pre-rendered
`entry.png` into `$MAKEFUN_OUTPUT_DIR` (default `/output`) and checks
the copy against the contest limits (at most 1 MiB, at most 1024 px a
side, whole PNG with a valid IHDR and IEND). Nothing is rendered at grade
time, and nothing is written into the repository directory. The picture
itself was drawn locally by `work/render.py` (Pillow) from the dated
dossier in `work/STORIES.md`.

## Verification

- `entry.png`: 1024×1024, 217,336 bytes,
  sha256 `10ecae9cabfdb481a90418c5a911f5445aa13043dd4b4764560d135ab63eb493`
- Every story checked against named reporting of 5 December 2026
  (Reuters, AP, BBC, FBI, Euronews, Al Jazeera, Straits Times, Doha News,
  WSJ, UKMTO, Sky Sports, NPR, Independent, Uganda Police, Xinhua,
  ABC Australia, FIDE). Unverified claims are hedged ("IRGC says…",
  "Trump is said to…") and tagged CLAIM/REPORTED.
- Kit check and sandbox simulation (user `nobody`, read-only copy):
  see `GATE-RESULT.md` in the bounty directory.

## License

MIT — see [LICENSE](LICENSE).

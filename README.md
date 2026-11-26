# news-image-20261126 — Thursday 26 November 2026 in one image

[![news-image-20261126](https://make.fun/badge/news-image-20261126.svg)](https://make.fun/c/news-image-20261126/?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![rank](https://make.fun/badge/news-image-20261126/meongs123/news-image-20261126/rank.svg)](https://make.fun/c/news-image-20261126/?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![reward](https://make.fun/badge/news-image-20261126/meongs123/news-image-20261126/reward.svg)](https://make.fun/c/news-image-20261126/?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)

A make.fun bounty entry: a newspaper front page summing up the world's news
of **Thursday 26 November 2026** — 44 stories, 7 regions, 13 photo panels
around a central globe, one-line briefs, and a DATE CHECK box naming the
stories that are *not* 26 November news.

## The image

- Masthead: **Thursday 26 November 2026** in gold, with the sub-headline
  naming the day's three biggest genuinely-Thursday stories (Pongkor mine,
  Kim's tactical-nuclear call, Hormuz oil reaction), a count strip
  (44 stories · 7 regions · 14 fields) and a 6-cell numbers strip
  (Dow 50,182.95 +0.33%, S&P 7,182.78 −0.25% / Nasdaq 23,585.80 −0.62%,
  Nvidia $149.30 −3.91%, US GDP 4.3% / core PCE 3.3%, Pongkor 16 dead /
  10 trapped, Cairo 31 dead / 21 injured) — all Wed 25 Nov closes or
  Thu 26 Nov figures, re-verified against their sources.
- Lead tier (the GLOBE-GRID): a realistic Earth photo at the centre, flanked
  by the two biggest heroes — **Pongkor mine toll rises to 16 dead (16 dead, 10 still
  trapped)** and **Kim urges wider tactical-nuclear deployment** — with a
  wide **Hormuz oil** banner below and 10 small photo cards (Dow comeback,
  Trump tariffs, Macy's parade postponed, Cairo fire, Iowa blast, Netanyahu
  trial, Ukraine air-base strike, Nvidia downgrade watch, Shenzhou-24,
  Solomon Islands treaty).
- Region legend with all 7 regions labelled (Americas 13 · Asia 8 ·
  Europe 9 · Africa 4 · Middle East 5 · Oceania 1 · World 4 = 44).
- 31 one-line briefs, every one date-tagged, and a red-bordered DATE CHECK
  box (Iowa blast — Wed 25 Nov; Dow first above 50,000 — Tue 24 Nov;
  tariffs PROPOSED, not imposed — Wed 25 Nov; Huawei verdict — Tue 24 Nov;
  Miss Universe — Tue 24 Nov; COP31 ended Sun 22 Nov, no COP32 in 2026;
  Andy Taylor died Mon 23 Nov).
- Every photo is an original AI-generated illustration made for this entry.
  No real news photographs, no identifiable real people, no text inside any
  photo. The headlines carry the verified news.

## Facts, frozen at build time (Thu 26 Nov ~11:15 WIB; freeze pass ~20:00 WIB)

- Pongkor (Bogor): **16 dead, 10 still trapped** of 26; search rain-halted
  Thu (West Java Police via CNBC Indonesia, Thu 26 Nov; Reuters). This
  supersedes the Wed figures (9 dead / 17 trapped) and the Thu early
  figures (13 dead / 13 trapped).
- Kim inspected nuclear facilities Wed 25 Nov; KCNA **reported Thu 26 Nov**:
  tactical nuclear weapons "across multiple domains".
- Hormuz: oil rose Thu on mine strikes; WTI closed Wed at **$84.08, +2.47%**.
  IRGC mine claims are **unverified** — the image says so.
- Dow erased a **1,100+ point** intraday plunge to close Wed at **50,182.95,
  +0.33%** — its second straight close above 50,000 (first: Tue 24 Nov,
  50,018.70). US markets closed Thu for Thanksgiving.
- Trump tariffs on 14 partners are **PROPOSED** (announced Wed 25 Nov),
  not in force: comments due 5 Jan 2027, hearings 25 Jan.
- Macy's 100th Thanksgiving parade **postponed to Sat 28 Nov, 08:30 ET** —
  first weather postponement ever. Philadelphia's parade was **cancelled**.
- Cairo Ring Road tanker fire: **31 dead, 21 injured** (Wed evening,
  preliminary, Health Ministry).
- **Evening freeze pass ~20:00 WIB Thu 26 Nov:** 3 same-region swaps
  (Ukraine Transneft oil-hub strike, Bangkok Bangchak refinery blast,
  Dell record revenue $54.9bn) + Pongkor 16 dead / 10 trapped + Nikkei
  Thu close +0.86% to 57,499.16; 44 stories, region counts intact.

## Files

- `main.ts` — the entrypoint (Node 22, stdlib only): runs `compose.py`,
  guards the PNG signature, the 1 MiB cap, the 1024×1024 size, and a
  byte-identical copy to `/output/entry.png`.
- `entry.png` — the image (1024×1024), composited by `compose.py`.
- `compose.py` — the deterministic renderer (PIL, no clock, no randomness,
  no network). It fails loudly instead of truncating: any headline, deck
  or brief that needs more lines than its box allows raises.
- `stories.py` — the 44-story slate with regions, numbers and DATE CHECK.
- `assets/` — the 14 fixed photo assets (globe + 7 hero + 6 lead photos),
  JPEG quality 80. `design.md` in the research folder records the layout.

## Verify locally

```sh
python3 compose.py            # regenerates entry.png (deterministic)
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

## License

MIT — see `LICENSE`.

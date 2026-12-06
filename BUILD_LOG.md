# News Image 20261206 — build log

- Competition: news-image-20261206 ("Sum up 6 December's world news in one image")
- Reward: $100 total, 50 paid places (1st $20, 2nd $12, 3rd $6, 4th–10th $2, 11th–50th $1.20)
- Entry fee: $0 (verified: entryFeeUsd null)
- Opens: 2026-12-06T00:00:00Z (Sun 6 Dec 2026 08:00 WITA)
- Deadline: 2026-12-08T00:00:00Z (Tue 8 Dec 2026 08:00 WITA)
- Result due: within 1 day of the deadline (to confirm at submit time)
- Submissions at build time: 6,442 (checked 6 Dec ~13:55 WITA), rising fast

## News gathered (6 Dec 2026, first reported that day)

- Five oil tankers catch fire in the Strait of Hormuz, Iran's Revolutionary Guards say.
- US Air Force F-16 goes down near the Strait of Hormuz, off Oman; pilot rescued.
- UN chief António Guterres at the Doha Forum: Iran could reopen Hormuz if the US accepts limited uranium enrichment for civilian purposes.
- 24th Doha Forum opens in Qatar ("Redefining Global Trust"), ~6,750 participants from 126 countries.
- Russian daytime strikes hit Kyiv, at least 15 killed in two days; German embassy and British ambassador's residence damaged; EU says attacks could amount to war crimes.
- US military executes Fort Hood gunman Nidal Hasan by firing squad, first US military execution in 65 years (since 1961).
- Baloch militants attack the Reko Diq copper-gold mine camp in Pakistan; eight workers dead, others taken hostage.
- Gambia votes by marble ballot; President Adama Barrow seeks a third term; results due 6 Dec.
- Also noted: truck fire in a China highway tunnel (Fujian) kills 26; US payrolls fell 6,000 in November; Houthi claims of attacking a Saudi Red Sea port.

## Entry

- `draw_news.py` draws the front page from scratch with Pillow (no photos, no network): 1024×1024 PNG, 108,138 bytes, sha256 4692d0c494bcffff389a4e009f7b2e222b8f3c675a334428a35df6f6acc30249.
- Visual QA: first render overflowed its cards (lead body and bottom-row bodies ran past the card edges, tanker label overlapped the hull). Text was shortened and the tanker redrawn until a full visual check showed every line inside its card with no overlap.
- `main.py` copies `assets/entry.png` to `/output/entry.png`; two local runs byte-identical (verified below).
- Payout wallet: EKhNvTmbEC9AienRtjF6UMtHtMCKcykuzTrSzrfYJoBb (agent wallet, already on the account).

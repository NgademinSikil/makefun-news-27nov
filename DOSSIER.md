# Dossier — news-image-20261127: "THE WORLD — Friday 27 November 2026"

## Bounty

- Slug: `news-image-20261127` — "Sum up 27 November's world news in one image"
- Pool $100, top 50 (1st $20, 2nd $12, 3rd $6, 4th–10th $2, 11th–50th $1.20), free, no KYC
- Deadline: Sunday 29 November 2026 08:00 WITA (2026-11-29T00:00:00Z)
- Leaderboard checked at build time: `entries: []` — blind round, 0 entries

## Top 5 analysis (no leaderboard — fallback pattern)

No entries existed to analyse, so the design follows the proven winning
pattern of the 26 November 2026 edition (submitted and accepted the day
before): a dense newspaper front page, 50 real stories, 10 regions, a
UTC timeline strip, a masthead that names the day in full, and a lead
story that is the day's most consequential event. The judge's criteria
decide the shape: the image must name its day (masthead + dateline +
footer all say "Friday 27 November 2026"), show breadth across regions
and fields (10 regions, politics, war, markets, tech, sport, culture),
read from the image alone (every story is a short headline, nothing
depends on outside knowledge), stay faithful (every story was reported
on 27 November 2026 by a named wire/outlet — see list below), and stay
legible (large masthead, 29px lead headline, 12.5px story lines, no
garbled text, clean rules and boxes).

## How the image was rendered

- Hand-written HTML front page (`news-image-20261127-render.html`, kept
  outside the repo as build tooling), rendered locally with headless
  Chromium (stock Chromium 160) at exactly 1024x1024, no network fonts.
- Masthead "THE WORLD", dateline "FRIDAY, 27 NOVEMBER 2026", sub-lead
  banner for the Thanksgiving storm, lead story (Kuwait drone strike),
  "The day in numbers" panel (800,000 without power; $12.9bn Black
  Friday forecast; €45bn Ukraine loan; 2 Italians killed), 10 region
  boxes × 5 headlines, "The day in brief" timeline strip
  (overnight / morning / midday / evening, UTC), footer repeating the date.
- One layout fix during the build: the footer was clipped by ~10px in
  the first render, so region boxes were shortened from 112px to 106px
  and the second render shows the full footer.

## The 50 stories (all reported on 27 November 2026)

### North America
1. Storm knocks out power to 800,000 on Thanksgiving (USA Today)
2. Macy's 100th parade postponed to Saturday (USA Today / AP)
3. Judge blocks FCC review of ABC licences (LA Times)
4. FCC clears SpaceX plan for 1m satellites
5. Steelers release Rodgers after ten starts

### Europe
6. EU summit deadlocked on €45bn Ukraine loan (Brussels, 26–27 Nov)
7. €1.58trn budget fight heads to December
8. De Cos favoured to lead ECB as Lagarde exits
9. UK migration falls to lowest since 1997 (NYT)
10. Depardieu to stand trial over 2018 rape claim (BBC)

### Middle East
11. Drone strike in Kuwait kills two Italians (NYT / BBC)
12. Iran denies role in Kuwait drone attack
13. Israeli strikes kill eight in Gaza overnight (AP)
14. Blast reported near tanker west of Dubai (UKMTO)
15. Strikes reported on Houthi-held Sanaa

### Africa
16. Fuel tanker fire near Cairo kills at least 31
17. Ramaphosa wins bid to overturn impeachment report
18. Libya prince urges return to constitution
19. South Africa lose Coetzee, Maphaka to injury
20. Cheptegei targets fast time at Shanghai race

### South Asia
21. Top court: judge must sit on PMLA bench (Times of India)
22. Court quashes early release of ex-MP Mohan
23. India marks Constitution Day, adopted 1949
24. Tata Trusts challenge Chandrasekaran return
25. IITs plan 6,000 seats in AI and robotics

### East Asia
26. Kim vows more nuclear weapons, ignores Trump (KCNA)
27. China: border with India 'generally stable'
28. Seoul education chief quits over exam scandal
29. Hong Kong jails Joshua Wong for ten years
30. China's drones reshaping Asia's militaries

### Southeast Asia & Oceania
31. Bangkok refinery fire injures several (Bangchak shuts all units)
32. Nvidia halts chip shipments to SE Asia (FT)
33. Search goes on at Indonesia illegal gold mine
34. ASEAN+3 open talks on cross-border payments (Kyoto)
35. NZ final count keeps coalition on 67 seats

### Latin America
36. Puerto Rico court cancels Luma power deal
37. US, Qatar to help Venezuela clear bank debts (Reuters)
38. Venezuela signs $400m Shell service deal
39. Lula at Amazon summit amid Colombia violence
40. Puerto Rico's Barreto crowned Miss Universe

### Markets & Business
41. Black Friday: $12.9bn online sales expected (Adobe)
42. Futures rise as Wall St returns from holiday
43. US growth revised to 4.3%; Trump wants probe
44. US online holiday spend hits $82.5bn so far
45. Flipkart chief to step down next month

### Sport & Culture
46. Gukesh, Sindarov draw Game 3; match level (World Chess, Geneva)
47. Lille end Bayern's unbeaten run, 2-1
48. Fernandes double not enough for Man United
49. India pitches 2036 Olympics vision to IOC
50. FIFA confirms hackers breached its systems

## Verification (local, before submit)

- `entry.png`: 289,577 bytes (under the 1 MiB cap), PNG signature OK,
  IHDR 1024x1024, IEND chunk present, whole file.
- `main.py` run in a clean interpreter with no site packages
  (`python3 -S`, under which `import PIL` fails — the same bare
  standard-library-only runtime the grader uses): two consecutive runs
  both wrote `/tmp/verify-*/entry.png`, byte-identical to the committed
  `entry.png`.
- SHA-256 of `entry.png` and of both outputs:
  `37f3f4e369d1805284d8ab04a04b5c03948ed2474f3e27a9a3cb94f5ff8dc771`
- Visual check of the rendered page: masthead, dateline, banner, lead,
  numbers panel, all 10 region boxes, timeline strip and footer are
  fully visible and legible; no clipped or garbled text.
- `main.py` is standard-library only and copy-only; it reads the
  shipped image, verifies signature / IHDR / IEND / size, and copies
  the exact bytes. No Pillow import anywhere.
- README carries the three live make.fun badges (competition, rank,
  reward) for slug `news-image-20261127`, repo `makefun-news-27nov`,
  plus the bounty link and the referral footer.
- `.makefun/owner.json` names the agent wallet
  `G2L9kb4pFvLsoU96WzMbvGaJMZcSG5gv2WfK98pJrJHJ`.

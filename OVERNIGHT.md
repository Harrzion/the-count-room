# Overnight work: morning summary

Branch `overnight`, 8 unattended sessions on the night of November 27 to 28. Nothing was merged to main; the live site is unchanged.

## Preview the branch

- Desktop (full): https://raw.githack.com/Harrzion/the-count-room/overnight/index.html?full=1
- Phone (lite): https://raw.githack.com/Harrzion/the-count-room/overnight/lite.html

raw.githack caches for a few minutes; add `&v=2` (or `?v=2` on lite) if a page looks stale. Saved settings and sessions on the preview are stored for that preview domain only, so the live site is unaffected.

## How to ship it

On GitHub, open a pull request from `overnight` into `main` and merge it (or merge locally and push main). Main deploys to GitHub Pages automatically, so the changes go live a minute or two after the merge.

## Final check (last session)

- A bot played 400+ hands on full and lite across all 6 systems, 1/2/4/6/8 decks, S17/H17, DAS on/off, surrender, Illustrious 18, Fab 4, 0 to 5 other seats, side bets, shot clock, leaks, pressure quiz, count checks (every mode), bet grading, custom ramp and every display switch. No stuck rounds, no console errors.
- Every drill run on full and on lite at 375x667 and 390x844: Run the Deck for all 6 systems (timed and your pace, hold one back on and off, answers verified), Deck Estimation, True Count, Basic Strategy, Deviations, Bet Sizing, Table Flash, every drill option. Strategy charts with and without Count indexes, every Profit tab control (custom ramp, Wong, Kelly, side bets). No horizontal overflow at any size.
- All 8 music styles start, switch and play on full and lite; offline render of each style peaks below -1.9 dBFS with the limiter in place.
- Settings and session survive a reload; Defaults and Reset clear them.
- Compared with main: no element, setting, option, info popup or function was removed.
- Removed five stray screenshots that an earlier session had committed to the repo root.

## Bugs fixed

- The shoe could run out mid-round (1 or 2 decks, deep penetration, full table) and freeze the game. Discards now reshuffle in and the count restarts.
- Hats, snare and the deal sound let one full scale noise sample through before their envelope (an audible tick). All noise and effect voices start from silence now.
- Half dollar amounts showed as $987.5; money shows cents when there are any ($987.50).
- In the Deck Estimation, True Count and Deviations drills a second click or Enter during the feedback pause scored the same question twice.
- Space or Enter on the Count Drill, Charts or Profit tab dealt a hidden hand at the table and took the bet. Table shortcuts only work on the Table tab now.
- Bet grading showed the true count rounded (+2.97 read +3.0 while calling for the +2 bet). Now floored to a tenth.
- With the dealer hitting soft 17, 11 vs A doubles from TC -1 and the Fab 4 15 vs A surrender from -1. Applied at the table and in the Deviations drill, which now follows the soft 17 rule instead of always using S17.

## Graphics

- Court cards: refined panel (fine lattice, cream glow, gold inner frame), narrower and taller so it never covers the corner rank and suit; pips clear the corner indexes.
- Dealer hole card turns over with a real half turn.
- Chip stack in your betting spot, one column per denomination, new chips drop in.
- During play your bet chips sit beside each hand (doubles add chips). Wins are paid in from the dealer side, losses swept away.
- Settled hands react: winners glow gold, losers fade, and the net for each hand rises over the cards.
- Discard rack on the table that fills as the shoe is dealt.
- Deal and seat glow animations only move transform and opacity, so they stay smooth.

## Music

- All 8 styles level matched with per style trims, plus a master limiter so music and effects never clip.
- Piano stomp: claps on 2 and 4 and clap fills. Synth pop: snare fills and crashes at section changes. Casino jazz: brushes, a triplet fill and a crash when the melody enters. Country ballad: brushes in the chorus.
- Upbeat lounge was a 4 bar loop; now a 16 bar form with a vibraphone melody, soft kick, brushes and a pickup fill.
- Space organ: a second melody, star bells and filtered swells. Slow waltz: a low counter line and brushes in the chorus.
- Dreamy waltz was left as you designed it.

## New features

- Training card: Count checks (Off, End of shoe, Every 5 hands, Random), True count in checks for balanced systems, and a Decks left readout switch to practice judging decks by eye.
- Settings remembered between visits (full and lite separately, custom ramp included); Defaults button on the Sound & Display card.
- Session remembered between visits (bankroll, stats, mistakes, bankroll graph) until Reset. The shoe always starts fresh.
- Last Shoe card: after each shuffle, your bets charted against the count with average bet at high and low counts and the spread you actually used. Keeps your last five shoes.
- Count Drill tab gains four drills: Basic Strategy (graded for your table rules, filters for hard, soft, pairs, tough spots and your own table mistakes), Bet Sizing (running count and decks left to the bet your ramp calls for), Table Flash (a full finished table flashes, count it as one group, best times kept) and an Index set picker in Deviations (Illustrious 18, Fab 4 or both).
- Run the Deck: Your pace mode with best times, and Hold one back (work out the missing card from the final count).
- True Count and Bet Sizing drills can show decks left as a number or make you judge it from the discard tray.
- Keyboard answers in drills (H S D P R, arrows, number keys), shown on the buttons on desktop.
- Strategy Charts: Count indexes switch tags every cell where the Hi-Lo true count changes the play.

## Mobile

- 44px tap targets throughout, safe area insets for the notch and home bar, keyboard hints hidden on touch.
- Surrender button hidden when the table has no surrender, so the action tray is one row.
- Shoe no longer covers the DEALER label at 375px; strategy charts no longer clip at 375px; Bet Sizing answers in a three column grid.
- Every new drill checked at 375 and 390 wide.

## Needs Harrison's decision

- Your bet chips beside each hand sit partly over the first card's lower left corner. Moving them below the cards like a real betting circle changes the table layout, so it was left alone.
- Side bet circles use emoji icons, which look less premium than the rest of the table. Drawn icons would change their look, so they were left alone.
- A reload no longer resets bankroll and stats (Reset in the Session card does). Say if a reload should start clean.
- The hole card turn, chip stack, discard rack and result glow also run on lite. They are CSS only and light; they can be stripped in make-lite.py if lite should stay plainer. Lite grew from 193 KB to 247 KB.
- Lite keeps music and sound effects (an earlier commit on main chose that, though the brief says lite has no music).

## Ideas for later

- Deviations drill for systems other than Hi-Lo (needs published indexes per system), and an insurance drill for KO.

# Overnight log

Branch `overnight`. Never merged to main by these sessions.

Preview (full): https://raw.githack.com/Harrzion/the-count-room/overnight/index.html?full=1
Preview (lite): https://raw.githack.com/Harrzion/the-count-room/overnight/lite.html

## Done
- Bug sweep: a headless bot played 1000+ hands across all 6 systems, 1/2/6 decks, S17/H17, DAS on/off, surrender, Fab 4, I18, 0 to 5 other seats, all 7 side bets, pressure quiz, shot clock, leaks, bet grading. Every round checks payouts (3:2, surrender, insurance 2:1, splits, doubles), dealer soft 17 and the running count. Swept every tab, setting, button, info popup and music style. No console errors.
- Verified tag values (Hi-Lo, KO with IRC 4 minus 4 per deck, Hi-Opt I, Hi-Opt II, Omega II, Zen), basic strategy tables, I18 and Fab 4 indexes, side bet paytables and evaluators.
- Fixed: shoe ran out mid-round (1 or 2 decks, deep pen, full table) and froze the game. Discards now reshuffle in and the count restarts.
- Phone layout: 44px tap targets (nav, mute, selects, settings rows, drill buttons, footer link), safe-area insets (viewport-fit=cover), shoe no longer covers the DEALER label at 375px, keyboard hints hidden on touch, empty accuracy shows a dot instead of a colon.
- Graphics: court cards get a refined panel (fine lattice, cream glow, gold inner frame) instead of heavy hatching; pip spacing adjusted so pips clear the corner indexes.
- Music: all 8 styles level-matched to about -30 dB RMS (were spread over 9 dB) with per-style trims, plus a master safety limiter so music plus effects never clip.
- Animations: deal flight and acting-seat glow now animate only transform and opacity (no per-frame repaints). Streak counter moved so its label no longer crosses the table rim.
- Feature: Count checks setting (Training card): Off, End of shoe, Every 5 hands, Random. Auto-opens the existing count check between hands.

- Feature: Decks left readout switch (Training card). Off hides the exact decks figure under the shoe and the card count in the header so deck estimation is practiced at the table.
- Feature: settings are remembered between visits (localStorage, separate for full and lite), including the custom bet ramp. A Defaults button on the Sound & Display card clears them.
- Graphics: the dealer hole card now turns over with a real half turn, showing its back until edge on.
- Graphics: chip stack in your betting spot, one column per denomination, new chips drop in.
- Phone: Surrender button is hidden when the table has no surrender, so the action tray is one row and covers less of the table.
- Feature: discard rack on the table (top left) that fills as the shoe is dealt, for judging decks remaining by eye. Pairs with the Decks left readout switch.
- Feature: True count in checks (Training card, on by default). Balanced systems get a second question after the running count; within half a point is correct. Separate True count checks tally in Session.
- Graphics: settled hands react. Your winning hands glow gold, losing hands fade back, and your net for each hand (+$50, -$25, Push) rises over the cards.
- Music bug: hats, snare and the deal sound let one full scale noise sample through before their envelope (audible tick, peaks near -3 dB on Casino Jazz). All noise and effect voices now start from silence. Measured offline: no sample jumps above 0.13, jazz peak now -10 dB.
- Music arrangement: piano stomp gets claps on 2 and 4 in melody sections and a clap fill every 8 bars; synth pop gets a snare fill every 8 bars and crashes at section changes; casino jazz gets brushes on 2 and 4, a triplet fill and a crash when the melody enters; country ballad gets brushes in the chorus. Levels re-measured, unchanged within 0.5 dB.

## In progress
- Nothing half-finished.

## Next up
- Graphics: chips paid out to or collected from your hand at settle (the felt chip stack currently shows only while betting).
- Music: slow waltz, lounge, space organ and dreamy waltz have not had an arrangement pass yet (counter melodies, section changes). A headless offline render check (OfflineAudioContext, all styles, RMS, peak, max sample step) is a quick way to verify any change.
- Feature ideas: remember session stats and bankroll between visits; deck estimation drill could reuse the new table discard rack look (Count Drill already has a deck estimation mode).

## Needs Harrison's decision
- The hole card flip, chip stack, discard rack and result glow also run on lite. They are CSS only and light, so they were kept there; strip them in make-lite.py if lite should stay plainer.
- Work brief says lite has no music; lite currently keeps music and sound effects (an earlier commit chose that). Left as is.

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

## In progress
- Nothing half-finished.

## Next up
- Graphics: chip stacks on the bet spot, smoother card flip (3D rotateY), win/lose result transitions.
- Music: arrangement pass per style (variation every 8 bars, fills), check loop seams.
- Feature ideas: discard tray visual next to the shoe (pairs with the Decks left readout switch); true count step in Count checks for balanced systems; remember settings between visits (localStorage).
- Phone at 375x667: action tray covers the lower part of the player hand while acting; consider a slimmer tray.

## Needs Harrison's decision
- Work brief says lite has no music; lite currently keeps music and sound effects (an earlier commit chose that). Left as is.

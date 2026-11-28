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
- Graphics: your bet chips now sit beside each of your hands during play (doubles add chips). At settle a win is paid in from the dealer side next to your bet, a loss is swept toward the dealer.
- Music: upbeat lounge was only a 4 bar comp loop; now a 16 bar form with a vibraphone melody (call, answer, call doubled an octave down), soft kick, brushes and a pickup fill. Level unchanged (about -30 dB RMS, peak -9.6 dB).
- Music: space organ gets a second melody in the loud half, soft star bells in the quiet half and filtered swells into and out of the loud section. Slow waltz gets a low counter line in the breath and second chorus, and brushes in the chorus. Levels re-measured, unchanged within 0.2 dB.
- Feature: session is kept between visits (bankroll, all Session stats, Mistakes, bankroll graph), separately for full and lite, until Reset. The shoe always starts fresh.
- Bug: half dollar amounts (after a surrender) showed as $987.5; money now shows cents when there are any ($987.50).
- Bug: in Deck Estimation, True Count and Deviations drills a second click or Enter during the feedback pause scored the same question twice.
- Feature: Basic Strategy drill (Count Drill tab). Random hand vs upcard, graded with the same book as the table for the rules set in Table Rules, filter for hard, soft or pairs, shows the book play and the reason, correct button highlighted. Checked on lite at 375px (no overflow, 44px targets).
- Feature: Basic Strategy drill hand filter gains Tough spots (the close calls) and Your mistakes (replays basic strategy hands you missed at the table; falls back to random hands with a note when none are logged).
- Feature: Last Shoe card (right rail). After each shuffle it charts your bet per hand against the count (true count, or running count for KO), with average bet at high vs low counts, the spread you actually used and the peak count. Hidden until the shuffle so it never leaks the live count; Reset clears it.
- Feature: Deviations drill has an Index set picker: Illustrious 18, Fab 4 surrenders, or both. Fab 4 values match the table engine.
- Feature: Run the Deck Pace option. Your pace advances on tap or Space, times the run, and keeps a best time per system, decks and cards per flash (only with a correct count; stored in localStorage, shared by full and lite).
- Bug: Space or Enter on the Count Drill, Charts or Profit tab dealt a hidden hand at the table (and took the bet). Table shortcuts now only work on the Table tab.
- Phone: strategy charts clipped their right column at 375px; now fit with margin. Drill switches (Live count) get a 44px tap area.
- Graphics: court card frame is narrower and taller so it never covers the corner rank and suit.
- Regression bot rerun this session: 300+ hands full and lite across systems, deck counts and rules, no console errors.
- Feature: Bet Sizing drill (Count Drill tab). Running count and decks left in a 6 deck Hi-Lo shoe, pick the bet your spread calls for (same ramp the table grades, custom ramp included). Decks left shown as a number or judged from the discard tray. Grading checked over 500 questions.
- Feature: True Count drill gets the same Decks left option (number or judge from the tray).
- Feature: Last Shoe card keeps your last five shoes with arrows to step back; saved with the session, cleared by Reset.
- Feature: keyboard answers in drills. H S D P R for Basic Strategy, left and right arrows for Deviations, number keys for Bet Sizing. Only active on the Count Drill tab.
- Bug: table bet grading showed TC rounded (a +2.97 read +3.0 while calling for the +2 bet). Now floored to a tenth.
- Phone: Bet Sizing answers in a three column grid at phone width, decks left on its own line. Checked at 375 and 390, no overflow.
- Regression rerun this session: KO 1 deck with surrender, side bets, deviations and count checks; Omega II 2 decks no DAS, 5 seats, shot clock; Zen 8 decks with leaks and pressure quiz. Running count matched a full replay of the shoe (burn card excluded) every round, no console errors. Lite played at 375 and 390.
- Feature: Table Flash drill (Count Drill tab). A finished round at a full table (3, 5 or 7 players plus dealer) flashes face up for 2, 4 or 7 seconds, or stays up and times you. Count every card as one group, any of the 6 systems. Cards turn face up again after you answer. Answers checked against a recount of the cards on screen for every system and seat count; fits at 375 and 390 with no overflow.
- Drill buttons show their keys on desktop (underlined H S D P R, arrows on Deviations, numbers on Bet Sizing); hidden on touch screens, where the table action underlines are also dropped.
- H17 indexes: with the dealer hitting soft 17, 11 vs A doubles from TC -1 (hit below) and the Fab 4 15 vs A surrenders from -1. Applies at the table and in the Deviations drill, which now follows the soft 17 rule in Table Rules (default is H17) instead of always saying S17.
- Regression rerun this session: 50+ hands full and lite including H17 with deviations, Fab 4 and surrender, every tab and drill. No console errors.
- Feature: Table Flash in Until I answer mode keeps a best time per system and number of players (correct counts only), shown in the prompt and after each answer.
- Feature: Run the Deck gets a Hold one back switch. One random card is removed before the run; after you answer, the result says what a full shoe ends at, what the missing card is worth and shows the card. Checked for all 6 systems (KO included), held runs keep their own best times.
- Feature: Strategy Charts get a Count indexes switch. Every cell where the Hi-Lo true count changes the play is outlined with a small tag (S+4, D+1, R+3, P+5), read from the grading engine so it follows soft 17 and surrender rules; a note adds insurance at +3. Remembered with the other settings. Fits at 375 with no overflow.
- Regression rerun this session: a bot played 60 hands each on full and lite (390 wide) with Illustrious 18, Fab 4 and surrender on, following the book; every decision graded correct, no console errors.

## In progress
- Nothing half-finished.

## Next up
- Music: dreamy waltz is the only style without an arrangement pass; it uses voices Harrison designed, so it was left alone. A headless offline render check (OfflineAudioContext per style, RMS, peak, max sample step) is the quick way to verify any music change.
- Feature ideas: Deviations drill for systems other than Hi-Lo would need published indexes per system; the insurance index under KO (unbalanced) could get its own drill.

## Needs Harrison's decision
- Your bet chips beside each hand sit partly over the first card's lower left corner and the seat outline. Moving them (for example below the cards, like a real betting circle) changes the table layout, so it was left alone.
- Side bet circles use emoji icons, which look less premium than the rest of the table. Replacing them with drawn icons changes their look, so it was left alone.
- Session persistence means a reload no longer resets the bankroll and stats. Reset in the Session card clears it. Say if a reload should start clean instead.
- The hole card flip, chip stack, discard rack and result glow also run on lite. They are CSS only and light, so they were kept there; strip them in make-lite.py if lite should stay plainer.
- Work brief says lite has no music; lite currently keeps music and sound effects (an earlier commit chose that). Left as is.

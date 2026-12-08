# POKEPYTHON , a Pokémon Card Collection Tracker

## Video Demo: https://youtu.be/jREmmZ6gNsY

## Description
Welcome to my cs50p project,
a Pokémon Card Collection Tracker called `Pokepython!`
  `Pokepython` is a mainly terminal-runed Python application that lets
you 1)record the cards you own, 2)how much you paid for them, and 3)how their value compares to the current market price.

## Context

As an avid Pokémon fan, I've always wanted a simple way to note down which
cards I have, what I paid for them, and how that compares to the market price.
Inspired by the Collectr app, and using the free resources at
[tcgdex.dev](https://tcgdex.dev), I built my own version as my CS50P final
project.

## Features

- **Add a card:** search by name and card number (e.g. `002` or `002/102`),
  then pick the exact match from a list showing name, set and market price.
- **Record what you paid:** after choosing a card, enter the price you bought
  it for.
- **Save to a portfolio:** each card is stored in `portfolio.csv` with its
  name, set, ID, the price you paid, the market price at the time of saving,
  and the net (market price minus price paid) at that time.
- **Compare portfolio:** re-fetches the live price of every saved card and
  prints "paid price" -> "current price" with the signed net for each card, followed by your overall net gain or loss.

## Files

- `project.py` – all program logic (price lookup, search, saving, comparing, main)
- `portfolio.csv` – created automatically the first time you save a card

## Design Concepts

# How are card data obtained?
 Cards are looked up through the API, saved to a local CSV file, and later re-priced against live TCGplayer market data to show your gain or loss on each card and across the whole collection.
**Two-step API lookup.** The TCGdex `/cards?name=` endpoint only returns brief summaries (id, name, localId), which don't include pricing.

 So the program first searches by name to get candidates, filters them by card number, and onlythen requests the full card record for each match.

 This avoids downloading full data for every card that shares a name, which may take up a lot of time and memory

**Normalising card numbers.** Users type numbers in different ways (`2`, `002`,`002/102`), and the API's `localId` isn't always formatted the same way.
 I split off anything after the `/`, then build a set of valid versions of the ID
(as typed, stripped of leading zeros with `lstrip("0")`, and zero-padded to
three digits). A card matches if its `localId` is in that set, so the user
doesn't need to know the exact format.

**Handling cards with no prices** Not every card has TCGplayer pricing, and the price key differs by finish (holofoil, normal, reverse holofoil and so on).
`get_price()` uses 'or {}' fallbacks and loops through whatever finishes exist, returning the first non-empty ' marketPrice', or '0.0' if there isn't one.
This stops the program crashing on cards with missing data, and the selection menu shows "N/A" for them.

**Letting the user choose between variations.** One name and number can match several printings across different sets, so the program lists every match rather than guessing, and the user picks which one they own.

**CSV for storage.** I chose a CSV file, based on what i learnt in cs50p, as well as for ease of use to the user!

The terminal will display "saved to portfolio.csv", making it easy for user to open whatever they just entered, allowing them also to copy it over somewhere if need be


## What iv learnt:
`csv.DictWriter` in append mode (`"a"`) so existing cards are never
overwritten, and the header row is written only if the file doesn't exist yet.
Comparing uses `csv.DictReader` in read mode, since nothing needs to be
modified.


## Future Improvements / In Hindsight

- **Outdated market price in the CSV.** Although TCGDex updates their price almost every day, The `market_price` and `net` columns area snapshot taken when the card is saved, so they don't update as prices move.

  The up-to-date figures only appear in the terminal when running "Compare
  Portfolio". In hindsight, I could have had the comparison rewrite the CSV
  with the latest prices and nets, so the file always reflects the current
  market.
- **Cards with no price show a misleading net.** If a card has no TCGplayer
  pricing, `get_price()` returns `0.0`, so the net becomes the negative of
  what was paid and the card looks like a total loss.

   A better approach would be to detect missing prices and show "N/A" or skip those cards when calculating the totals.
- **View, edit and remove cards.** The program can currently only add cards and compare them. A future version could let the user list their collection,fix a mistyped purchase price, or delete a card they've sold.

## Credits

- Card data and pricing: [TCGdex](https://tcgdex.dev)
- Inspiration: the Collectr app (https://getcollectr.com/)


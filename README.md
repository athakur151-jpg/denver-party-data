# denver-party-data

Listings data for the Denver Party App (Android). The app downloads `bar_nights.json` each time it opens, so new listings reach phones without reinstalling.

- `bar_nights.json`: recurring trivia, karaoke, live music, jams and bar theme nights, plus dated special nights, in the City and County of Denver only. Each entry's `url` is where it was sourced.
- `generator/`: script and source lists that produce the JSON (`python3 generator/gen_bars.py bar_nights.json`).

Refreshed weekly. Schedules change, so confirm with the venue before going.

## Sanford, FL

`sanford/` holds the same kind of data for the separate Sanford Party App (City of Sanford, FL only).

- `sanford/bar_nights.json`: what the Sanford app downloads each time it opens.
- `sanford/generator/gen_sanford.py`: builds it (`python3 sanford/generator/gen_sanford.py sanford/bar_nights.json`).

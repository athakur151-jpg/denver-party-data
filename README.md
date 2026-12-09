# denver-party-data

Listings data for the Denver Party App (Android). The app downloads `bar_nights.json` each time it opens, so new listings reach phones without reinstalling.

- `bar_nights.json`: recurring trivia, karaoke, live music, jams and bar theme nights, plus dated special nights, in the City and County of Denver only. Each entry's `url` is where it was sourced.
- `generator/`: script and source lists that produce the JSON (`python3 generator/gen_bars.py bar_nights.json`).

Refreshed weekly. Schedules change, so confirm with the venue before going.

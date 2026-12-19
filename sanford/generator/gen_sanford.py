"""Builds sanford/bar_nights.json: recurring bar nights in the City of Sanford, FL.
Run: python3 sanford/generator/gen_sanford.py sanford/bar_nights.json
Each entry's url is where the listing came from. Schedules change; re-check periodically."""
import json, re, sys, datetime

D = dict(Mon="MONDAY", Tue="TUESDAY", Wed="WEDNESDAY", Thu="THURSDAY", Fri="FRIDAY", Sat="SATURDAY", Sun="SUNDAY")
DW = "https://www.deviantwolfebrewing.com/events/"
EPIC = "https://epictriviafl.com/find-a-show/"
DEES = "https://www.deesbrosbrew.com/taproom-events/"
RHONDA = "https://www.rockinrhonda.com/"
FK = "https://findkaraoke.net/sanford"
OPEN = "https://sites.google.com/site/susiecoolsongs/open-mic-directory-central-florida"
ALLEY = "https://allmusicmagazine.com/venues/the-alley"
WEST = "https://www.livenation.com/venue/rZ7HnEZ17a07V/west-end-trading-company-events"
TUFFY = "https://tuffysmusicbox.com/events/"

def t(s):
    if not s: return None
    m = re.match(r"(\d+)(?::(\d+))?\s*(AM|PM)", s)
    h = int(m[1]) % 12 + (12 if m[3] == "PM" else 0)
    return f"{h:02d}:{int(m[2] or 0):02d}"

def slug(s): return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")

out = []
def add(title, cat, venue, addr, days=None, time=None, desc=None, price=None, url=None, date=None, weeks=None):
    key = date or "-".join(days)
    o = dict(id=slug(f"{cat}-{venue}-{title}-{key}"), title=title, category=cat, venue=venue, address=addr,
             city="Sanford", startTime=t(time), description=desc, price=price, url=url, verified=True)
    if weeks: o["weeksOfMonth"] = weeks
    if date: o["date"] = date
    else: o["days"] = [D[d] for d in days]
    out.append(o)

# ---- Trivia ----
add("Feisty Trivia", "TRIVIA", "Deviant Wolfe Brewing", "121 W 1st St", ["Wed"], "7 PM", "General-knowledge trivia, gift cards for top teams.", "Free", DW)
add("Epic Trivia", "TRIVIA", "Wop's Hops Brewing Co.", "419 S Sanford Ave", ["Wed"], "7 PM", "Weekly team trivia.", "Free", "https://epictriviafl.com/venue/wops-hops/")
add("New That! Trivia", "TRIVIA", "Dees Brothers Brewery", "210 Magnolia Ave", ["Wed"], "6:30 PM", "Weekly taproom trivia.", "Free", DEES)
add("Rockin' Trivia", "TRIVIA", "Rhonda's A Neighborhood Bar", "2617 S Orlando Dr", ["Tue"], "8 PM", "Free to play, prizes for the top 3 teams.", "Free", RHONDA)
add("Epic Trivia", "TRIVIA", "The Station Bar & Grub", "109 S Palmetto Ave", ["Tue"], "7 PM", "Weekly team trivia.", "Free", EPIC)
add("Epic Trivia", "TRIVIA", "Mellow Mushroom Sanford", "1831 Rinehart Rd", ["Wed"], "7 PM", "Weekly team trivia.", "Free", EPIC)
add("Epic Trivia", "TRIVIA", "Buster's Bistro", "300 S Sanford Ave", ["Thu"], "7 PM", "Weekly team trivia.", "Free", EPIC)

# ---- Karaoke ----
add("Karaoke with Rhonda", "KARAOKE", "Rhonda's A Neighborhood Bar", "2617 S Orlando Dr", ["Fri", "Sat"], "9 PM", "Karaoke hosted by Rhonda. Saturday is less certain, so call 407-330-3882 to confirm.", "Free", RHONDA)
add("Karaoke", "KARAOKE", "Buster's Bistro", "300 S Sanford Ave", ["Fri", "Sat"], "10 PM", "Weekend karaoke downtown.", "Free", FK)
add("Karaoke Night", "KARAOKE", "Throwbacks Sanford", "418 S Sanford Ave", ["Thu"], None, "Thursday karaoke. Start time not published.", None, FK)
add("Karaoke Night in the Venue", "KARAOKE", "West End Trading Co.", "202 S Sanford Ave", date="2026-12-26", time="9 PM", desc="Karaoke on the main stage.", price="Free", url="https://oazis.app/en/event/karaoke-night-in-the-venue-with-dj-ryan-sanford-2026-12-05")

# ---- Live music, jams, open mics ----
add("Blues Jam", "LIVE_MUSIC", "The Alley", "114 S Park Ave", ["Sun"], None, "Sanford's long-running blues jam. Players and listeners welcome.", "Free", ALLEY)
add("All-Genres Jam & Open Mic", "LIVE_MUSIC", "The Alley", "114 S Park Ave", ["Tue"], "7 PM", "Open jam with a rotating host.", "Free", OPEN)
add("All-Genres Jam & Open Mic", "LIVE_MUSIC", "The Alley", "114 S Park Ave", ["Wed"], "8 PM", "Open jam with a rotating host, runs late.", "Free", OPEN)
add("Live Bands on the Alley Stage", "LIVE_MUSIC", "The Alley", "114 S Park Ave", ["Thu", "Fri", "Sat"], None, "Local bands most nights.", None, ALLEY)
add("Groovin' on a Saturday Afternoon", "LIVE_MUSIC", "The Alley", "114 S Park Ave", ["Sat"], "2 PM", "Afternoon open stage, full backline, 15-minute slots.", "Free", OPEN)
add("Open Mic", "LIVE_MUSIC", "West End Trading Co.", "202 S Sanford Ave", ["Mon"], "9 PM", "All art forms, full PA, 20-minute slots. Sign-up 8:30 PM. 18+.", "Free", OPEN)
add("Open Mic with Rhenn Again", "LIVE_MUSIC", "Celery City Craft", "114 S Palmetto Ave", ["Wed"], "5:30 PM", "Beer-garden open mic.", "Free", OPEN)
add("Saturday Live Music", "LIVE_MUSIC", "Deviant Wolfe Brewing", "121 W 1st St", ["Sat"], None, "Live music at the taproom.", "Free", "https://tastychomps.com/2025/04/10-craft-breweries-to-try-in-sanford-florida.html")
add("Heart of Glass: Tribute to Blondie", "LIVE_MUSIC", "Tuffy's Music Box", "200 S Myrtle Ave", date="2026-12-26", time="8 PM", desc="Blondie tribute band.", url=TUFFY)

# ---- Bar theme nights, bingo, specials ----
add("Top 40 Hits with DJ Fabian", "THEME_NIGHT", "West End Trading Co.", "202 S Sanford Ave", ["Sat"], "9 PM", "DJ night in the front bar.", "Free", WEST)
add("Music Bingo", "THEME_NIGHT", "The Wet Spot", "112 S Park Ave", ["Mon"], "7 PM", "Epic Trivia music bingo.", "Free", EPIC)
add("Music Bingo", "THEME_NIGHT", "The Wet Spot", "112 S Park Ave", ["Thu"], "7:30 PM", "Epic Trivia music bingo.", "Free", EPIC)
add("Music Bingo", "THEME_NIGHT", "The Wet Spot", "112 S Park Ave", ["Sun"], "3 PM", "Afternoon music bingo.", "Free", EPIC)
add("Music Bingo", "THEME_NIGHT", "Tuffy's Music Box", "200 S Myrtle Ave", ["Sun"], "3 PM", "Afternoon music bingo.", "Free", EPIC)
add("Music Bingo", "THEME_NIGHT", "Mellow Mushroom Sanford", "1831 Rinehart Rd", ["Thu"], "7 PM", "Epic Trivia music bingo.", "Free", EPIC)
add("Music Bingo", "THEME_NIGHT", "El Zocalo Mexican Restaurant", "406 S Sanford Ave", ["Tue"], "7 PM", "Epic Trivia music bingo.", "Free", EPIC)
add("Beer Bingo with the Brothers", "THEME_NIGHT", "Dees Brothers Brewery", "210 Magnolia Ave", ["Tue"], "7 PM", "Beer bingo (the 4th Tuesday is charity bingo instead).", "Free", DEES, weeks=[1, 2, 3, 5])
add("Ritz Theater Charity Bingo", "THEME_NIGHT", "Dees Brothers Brewery", "210 Magnolia Ave", ["Tue"], "7 PM", "Charity bingo benefiting the Ritz Theater.", None, DEES, weeks=[4])
add("Beer Pong", "THEME_NIGHT", "Rhonda's A Neighborhood Bar", "2617 S Orlando Dr", ["Fri"], "9 PM", "Beer pong tournament, $5 buy-in. Karaoke the same night.", "$5", RHONDA)
add("Steel Dart Tournament", "THEME_NIGHT", "Rhonda's A Neighborhood Bar", "2617 S Orlando Dr", ["Wed"], "7 PM", "Check-in 7 PM, first dart 7:30. $10 buy-in, 20 players max.", "$10", RHONDA)
add("Tabletop Thursday", "THEME_NIGHT", "Deviant Wolfe Brewing", "121 W 1st St", ["Thu"], None, "Board game night. Bring a game or grab one off the shelf.", "Free", DW)
add("4th Annual Santa Crawl", "THEME_NIGHT", "Downtown Sanford breweries", "121 W 1st St", date="2026-12-20", time="4 PM", desc="Santa-themed crawl of downtown breweries, hosted by the Sanford Brewers Alliance (4-8 PM).", url=DW)
add("Noon Year's Eve Party", "THEME_NIGHT", "Deviant Wolfe Brewing", "121 W 1st St", date="2026-12-31", time="12 PM", desc="Daytime New Year's Eve party, noon to 7 PM.", url=DW)
add("It's a 2000's NYE Party", "THEME_NIGHT", "Tuffy's Music Box", "200 S Myrtle Ave", date="2026-12-31", time="9 PM", desc="2000s-themed New Year's Eve party.", url=TUFFY)
add("Punknites New Year's Eve Rager", "THEME_NIGHT", "West End Trading Co.", "202 S Sanford Ave", date="2026-12-31", time="9 PM", desc="Punk New Year's Eve party.", price="Free", url=WEST)

# Drop dated specials that have already passed.
today = datetime.date.today().isoformat()
out = [o for o in out if o.get("date", "9999") >= today]
ids = [o["id"] for o in out]
assert len(ids) == len(set(ids)), "duplicate ids"
doc = {"_comment": f"Bar nights in the City of Sanford, FL compiled {today} from published listings (url field = source). Schedules change; re-check periodically. days: MONDAY..SUNDAY, or date (YYYY-MM-DD) for one-off special nights.", "barNights": out}
json.dump(doc, open(sys.argv[1], "w"), indent=1, ensure_ascii=False)
print(len(out), "listings")

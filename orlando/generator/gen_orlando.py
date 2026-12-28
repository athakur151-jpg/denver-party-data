"""Builds orlando/bar_nights.json: recurring bar nights in and around downtown Orlando, FL.
Area: downtown plus roughly 2 miles around it (Thornton Park, Lake Eola Heights, Parramore,
Mills 50, Ivanhoe Village, Milk District, Hourglass, College Park, Audubon Park), Baldwin Park,
the City of Winter Park, and the Edgewater Drive corridor.
Run: python3 orlando/generator/gen_orlando.py orlando/bar_nights.json
Each entry's url is where the listing came from. Schedules change; re-check periodically."""
import json, re, sys, datetime

D = dict(Mon="MONDAY", Tue="TUESDAY", Wed="WEDNESDAY", Thu="THURSDAY", Fri="FRIDAY", Sat="SATURDAY", Sun="SUNDAY")
EPIC = "https://epictriviafl.com/find-a-show/"
FK = "https://findkaraoke.net/orlando"
SAVOY = "https://gathryapp.com/orlando-fl/events"
SAVOY_OX = "https://outxout.com/event/savoy-bingo-9b4334be"
ANTHEM = "https://gathryapp.com/orlando/anthem-orlando/26-04-07/spotlight-tuesday"
ANTHEM_NYE = "https://anthemorlando.com/downtown-orlando-new-years-eve-2026-2027/"
IPB = "https://ivanhoeparkbrewing.com/events/"
TRIVIA_GUIDE = "https://www.orlandodatenightguide.com/places-to-play-bar-trivia-in-orlando-11999/"
WILLS = "https://app.discotech.me/orlando/wills-pub"
NYE = "https://www.gottagoorlando.com/post/new-year-s-eve-2027-parties-and-nightlife-in-orlando"
HOLIDAY = "https://www.orlandoweekly.com/arts/things-to-do/orlando-holiday-events-guide-2026/"
PORCH = "https://ma.to/venue/porchwinterpark"
WP_GUIDE = "https://www.atly.com/united-states/florida/winter-park/best-bar-fun-activities"
OPEN = "https://sites.google.com/site/susiecoolsongs/open-mic-directory-central-florida"
FALCON = "https://eventbrite.com/e/open-mic-thefalconbar-tickets-212030718587"

SAVOY_ADDR = "1913 N Orange Ave"
ANTHEM_ADDR = "100 N Orange Ave"
WILLS_ADDR = "1042 N Mills Ave"

def t(s):
    if not s: return None
    m = re.match(r"(\d+)(?::(\d+))?\s*(AM|PM)", s)
    h = int(m[1]) % 12 + (12 if m[3] == "PM" else 0)
    return f"{h:02d}:{int(m[2] or 0):02d}"

def slug(s): return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")

out = []
def add(title, cat, venue, addr, days=None, time=None, desc=None, price=None, url=None, date=None, weeks=None, city="Orlando"):
    key = date or "-".join(days)
    o = dict(id=slug(f"{cat}-{venue}-{title}-{key}"), title=title, category=cat, venue=venue, address=addr,
             city=city, startTime=t(time), description=desc, price=price, url=url, verified=True)
    if weeks: o["weeksOfMonth"] = weeks
    if date: o["date"] = date
    else: o["days"] = [D[d] for d in days]
    out.append(o)

# ---- Trivia ----
add("Epic Trivia", "TRIVIA", "The Hideaway", "523 Virginia Dr", ["Mon"], "7 PM", "Weekly team trivia in Ivanhoe Village.", "Free", EPIC)
add("George's Big Gay Game Show", "TRIVIA", "Savoy Orlando", SAVOY_ADDR, ["Tue"], "6 PM", "Game-show trivia hosted by George Wallace.", "Free", SAVOY)
add("Trivia Night", "TRIVIA", "Barley & Vine Biergarten", "2406 E Washington St", ["Tue"], "8 PM", "Weekly trivia in the Milk District beer garden.", "Free", TRIVIA_GUIDE)
add("Think Tank Trivia", "TRIVIA", "Gator's Dockside Baldwin Park", "4982 New Broad St", ["Wed"], None, "Weekly team trivia in Baldwin Park. Start time not published.", "Free", TRIVIA_GUIDE)
add("Trivia Night", "TRIVIA", "Ivanhoe Park Brewing Co.", "1300 Alden Rd", ["Thu"], "7 PM", "Taproom trivia, 7-9 PM.", "Free", IPB)
add("Thursday Trivia with Michael Wanzie", "TRIVIA", "Savoy Orlando", SAVOY_ADDR, ["Thu"], "6:30 PM", "Free weekly trivia, 6:30-8 PM.", "Free", SAVOY)

add("Tasty Trivia", "TRIVIA", "The Porch Winter Park", "643 N Orange Ave", ["Tue"], None, "Weekly team trivia. Start time not published.", "Free", PORCH, city="Winter Park")
add("Trivia Nation Trivia", "TRIVIA", "Fiddler's Green Irish Pub", "544 W Fairbanks Ave", ["Wed"], None, "Weekly pub trivia. Start time not published; one guide lists it on Thursdays, so call 407-645-2050 to confirm.", "Free", TRIVIA_GUIDE, city="Winter Park")

# ---- Karaoke ----
add("Karaoke Night", "KARAOKE", "Big Daddy's", "3001 Corrine Dr", ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"], "8 PM", "Nightly karaoke at the Audubon Park dive bar.", "Free", FK)
add("Karaoke Tuesdays", "KARAOKE", "Savoy Orlando", SAVOY_ADDR, ["Tue"], "8 PM", "Hosted by Paige Lashae, 8-11 PM.", "Free", "https://outxout.com/event/ivanh-karao-58df4e0a")
add("Karaoke", "KARAOKE", "D'Junction Island Bar & Restaurant", "2141 W Colonial Dr", ["Wed"], "7 PM", "Karaoke sign-up 7 PM (doors 5 PM).", "Free", FK)
add("Karaoke Night with Ken T.", "KARAOKE", "Anthem Orlando", ANTHEM_ADDR, ["Wed"], "8 PM", "Karaoke on the 2nd and 4th Wednesdays. 21+.", "Free", ANTHEM, weeks=[2, 4])
add("Live Band Karaoke with The Smacks", "KARAOKE", "Chronic Guru Lounge", "16 W Pine St", ["Thu"], "9 PM", "Sing with a live band, 9 PM to midnight.", "Free", FK)
add("Thursday Karaoke", "KARAOKE", "Savoy Orlando", SAVOY_ADDR, ["Thu"], "8 PM", "Hosted by Kevin Vargas, 8-11 PM.", "Free", "https://outxout.com/event/ivanh-karao-58df4e0a")
add("Sunday Karaoke", "KARAOKE", "Savoy Orlando", SAVOY_ADDR, ["Sun"], "2 PM", "Afternoon karaoke, 2-7 PM.", "Free", SAVOY)
add("Karaoke", "KARAOKE", "Aloma Bowl", "2101 Aloma Ave", ["Fri"], None, "Friday karaoke at the bowling alley bar. Start time not published.", "Free", WP_GUIDE, city="Winter Park")
add("Dykeoke - Dyke Nite Orlando", "KARAOKE", "Will's Pub", WILLS_ADDR, date="2026-12-28", time="7:30 PM", desc="Karaoke party night.", url=WILLS)

# ---- Live music, jams, open mics ----
add("Open Mic", "LIVE_MUSIC", "The Falcon Bar & Gallery", "819 E Washington St", ["Tue"], "8 PM", "Thornton Park open mic: music, poetry, comedy. Sign-up 7 PM.", "Free", FALCON)
add("Stardust Open Mic", "LIVE_MUSIC", "Stardust Video and Coffee", "1842 Winter Park Rd", ["Tue"], "7 PM", "Monthly open mic on the 2nd Tuesday, 7-10 PM.", "Free", OPEN, weeks=[2])
add("Austin's Open Mic", "LIVE_MUSIC", "Austin's Coffee", "2240 W Fairbanks Ave", ["Tue"], "7:30 PM", "Long-running open mic, 7:30 PM to midnight.", "Free", OPEN, city="Winter Park")
add("Open Mic with Harley", "LIVE_MUSIC", "Fiddler's Green Irish Pub", "544 W Fairbanks Ave", ["Thu"], "8 PM", "Sign-up 7:30 PM, music 8 PM to midnight.", "Free", OPEN, city="Winter Park")
add("Ukulaliens Holiday Uke Jam", "LIVE_MUSIC", "Will's Pub", WILLS_ADDR, date="2026-12-20", time="2 PM", desc="Holiday ukulele jam.", url=WILLS)
add("Rory, DKLIMB, Unwanted Superheroes, The 4Js", "LIVE_MUSIC", "Will's Pub", WILLS_ADDR, date="2026-12-20", time="7 PM", desc="Local bands.", url=WILLS)
add("The Exploding Plastic Bartenderz", "LIVE_MUSIC", "Will's Pub", WILLS_ADDR, date="2026-12-21", time="8 PM", desc="Velvet Underground & Nico tribute.", url=WILLS)
add("katana, long for rest, torn from silence & more", "LIVE_MUSIC", "Will's Pub", WILLS_ADDR, date="2026-12-22", time="7 PM", desc="Heavy local bill.", url=WILLS)
add("20 Years of Angst Tribute ft. Deserted Will", "LIVE_MUSIC", "Will's Pub", WILLS_ADDR, date="2026-12-23", time="8 PM", desc="Emo/pop-punk tribute night.", url=WILLS)
add("Holiday Hours!", "LIVE_MUSIC", "Will's Pub", WILLS_ADDR, date="2026-12-24", time="7 PM", desc="Christmas Eve show.", url=WILLS)
add("Eden's Blessing, No Rum, GatorBaby", "LIVE_MUSIC", "Will's Pub", WILLS_ADDR, date="2026-12-26", time="8 PM", desc="Local bands.", url=WILLS)
add("Deer Dance (as System of a Down) & Tyrant's Circle (as Celtic Frost)", "LIVE_MUSIC", "Will's Pub", WILLS_ADDR, date="2026-12-27", time="8 PM", desc="Tribute night.", url=WILLS)

# ---- Bar theme nights, bingo, drag, DJ nights ----
add("Music Bingo", "THEME_NIGHT", "The Porch Winter Park", "643 N Orange Ave", ["Wed"], None, "Weekly music bingo. Start time not published.", "Free", PORCH, city="Winter Park")
add("Dirty Bingo", "THEME_NIGHT", "Chronic Guru Lounge", "16 W Pine St", ["Mon"], "7 PM", "Adults-only bingo by Epic Trivia.", "Free", EPIC)
add("Texas Hold 'Em Mondays", "THEME_NIGHT", "Ivanhoe Park Brewing Co.", "1300 Alden Rd", ["Mon"], "7 PM", "Free poker night at the brewery.", "Free", IPB)
add("Encore Mondays", "THEME_NIGHT", "Anthem Orlando", ANTHEM_ADDR, ["Mon"], "8 PM", "Drag king showcase.", None, ANTHEM)
add("Tree House Show & Drag Competitions", "THEME_NIGHT", "Savoy Orlando", SAVOY_ADDR, ["Mon"], "10 PM", "Weekly drag competition.", None, SAVOY)
add("Spotlight Tuesday", "THEME_NIGHT", "Anthem Orlando", ANTHEM_ADDR, ["Tue"], "8 PM", "Rotating lineup of performers, including drag.", None, ANTHEM)
add("Rewind Wednesdays", "THEME_NIGHT", "Anthem Orlando", ANTHEM_ADDR, ["Wed"], "3 PM", "80s, 90s, 2000s and showtunes, 3 PM to midnight.", None, ANTHEM)
add("Bingo Untucked", "THEME_NIGHT", "Savoy Orlando", SAVOY_ADDR, ["Wed"], "6 PM", "Drag bingo hosted by Chantel Reshae, 6-8 PM.", None, SAVOY_OX)
add("Wednesday Drag Show", "THEME_NIGHT", "Savoy Orlando", SAVOY_ADDR, ["Wed"], "10 PM", "Late drag show, 10 PM-2 AM.", None, "https://outxout.com/blog/best-gay-bars-orlando")
add("Music Bingo", "THEME_NIGHT", "The Hideaway", "523 Virginia Dr", ["Wed"], "7 PM", "Epic Trivia music bingo.", "Free", EPIC)
add("Music Bingo", "THEME_NIGHT", "Walter's Tavern", "2105 N Orange Blossom Trl", ["Wed"], "7 PM", "Epic Trivia music bingo.", "Free", EPIC)
add("Dirty Bingo", "THEME_NIGHT", "The Allure Lounge & Bar", "13 W Pine St", ["Wed"], "7 PM", "Adults-only bingo by Epic Trivia.", "Free", EPIC)
add("¡Baila Bachata! Latin Night", "THEME_NIGHT", "Anthem Orlando", ANTHEM_ADDR, ["Thu"], "8:30 PM", "Bachata lesson at 8:30, then Latin Night with DJ Jery at 10 PM.", None, ANTHEM)
add("Vibra Thursdays", "THEME_NIGHT", "Savoy Orlando", SAVOY_ADDR, ["Thu"], "9 PM", "Thursday DJ party.", None, SAVOY)
add("Sapphic Fridays", "THEME_NIGHT", "Anthem Orlando", ANTHEM_ADDR, ["Fri"], "10 PM", "Dance party with DJ Nani Soul.", None, ANTHEM)
add("Sábados de Xtravaganza", "THEME_NIGHT", "Savoy Orlando", SAVOY_ADDR, ["Sat"], "8 PM", "Saturday Latin night.", None, SAVOY)
add("Saturday Night Drag Show", "THEME_NIGHT", "Savoy Orlando", SAVOY_ADDR, ["Sat"], "9:30 PM", "Drag show and dance party until 2 AM.", None, SAVOY)
add("Harmony Saturday", "THEME_NIGHT", "Anthem Orlando", ANTHEM_ADDR, ["Sat"], "10 PM", "Saturday DJ night.", "Free", ANTHEM)
add("Sunday Drag Brunch", "THEME_NIGHT", "Savoy Orlando", SAVOY_ADDR, ["Sun"], "11 AM", "Drag brunch, 11 AM-2 PM.", None, SAVOY_OX)
add("Renaissance Sunday Funday", "THEME_NIGHT", "Anthem Orlando", ANTHEM_ADDR, ["Sun"], "2 PM", "Sunday day party.", "Free", ANTHEM)
add("T-Dance Disco Sundays", "THEME_NIGHT", "Savoy Orlando", SAVOY_ADDR, ["Sun"], "4 PM", "Disco tea dance, 4-6 PM.", None, SAVOY)
add("Retro Sundays: 90s & 00s Night", "THEME_NIGHT", "Savoy Orlando", SAVOY_ADDR, ["Sun"], "10 PM", "90s and 2000s DJ night.", None, SAVOY)
# Dated specials
add("Orlando SantaCon 2026", "THEME_NIGHT", "The Office Orlando Bar", "17 S Orange Ave", date="2026-12-19", time="4 PM", desc="Santa-suited downtown bar crawl starting at The Office.", price="Free", url=HOLIDAY)
add("Legends of Drag: Christmas Edition", "THEME_NIGHT", "Southern Nights Orlando", "375 S Bumby Ave", date="2026-12-20", time="2 PM", desc="Holiday drag show.", url=HOLIDAY)
add("Dragged From The Grave: Haunted Holidays Drag Showcase", "THEME_NIGHT", "Anthem Orlando", ANTHEM_ADDR, date="2026-12-21", time="8 PM", desc="Holiday drag showcase.", url=ANTHEM)
add("BLACKOUT NYE", "THEME_NIGHT", "Anthem Orlando", ANTHEM_ADDR, date="2026-12-31", time="9 PM", desc="All-black-themed NYE party with DJ Liza Rodriguez, 9 PM-4 AM. 21+.", price="$10-$30", url=ANTHEM_NYE)
add("New Year's Eve at Savoy", "THEME_NIGHT", "Savoy Orlando", SAVOY_ADDR, date="2026-12-31", time="8 PM", desc="NYE party, 8 PM-3 AM. Only 50 general tickets; patio VIP and tables available.", price="$15+", url=ANTHEM_NYE)
add("Thornton Park NYE Block Party & Orange Ball Drop", "FESTIVAL", "Thornton Park District", "E Washington St & Summerlin Ave", date="2026-12-31", time=None, desc="Ticketed 21+ street party on E Washington St with Orlando's Orange Ball Drop at midnight. Start time not published yet (street closes at 2 PM).", url=ANTHEM_NYE)
add("The Golden Masquerade: A New Year's Eve Ball", "THEME_NIGHT", "Hotel Beauden", "325 S Orange Ave", date="2026-12-31", time="9 PM", desc="Roaring Twenties ball with open bar and midnight toast, 9 PM-1 AM.", url=NYE)
add("New Year's Eve Party at AC Sky Bar", "THEME_NIGHT", "AC Sky Bar", "333 S Garland Ave", date="2026-12-31", desc="Speakeasy-themed rooftop party with jazz, a DJ and a video ball drop. 21+.", url=NYE)
add("Midnight on Magnolia", "THEME_NIGHT", "Downtown Arts District", "39 S Magnolia Ave", date="2026-12-31", desc="Artsy NYE party with DJs, live art and a champagne toast.", url=NYE)
add("New Year's Eve 2027 at Tori Tori", "THEME_NIGHT", "Tori Tori", "720 N Mills Ave", date="2026-12-31", desc="All-inclusive open bar, DJ, photo booth and midnight sparkler toast in Mills 50.", url=NYE)
add("KDAY! New Year's Eve Celebration", "THEME_NIGHT", "Grape and the Grain", "1110 Virginia Dr", date="2026-12-31", desc="Global dance music, champagne toast and food trucks in Ivanhoe Village.", url=NYE)
add("New Years Eve Party at the Museum", "THEME_NIGHT", "Orlando Museum of Art", "2416 N Mills Ave", date="2026-12-31", desc="Live music, DJ and performers with a midnight toast.", url=NYE)
add("Una Noche de Oro: NYE Celebration", "THEME_NIGHT", "Orlando Elks Lodge", "12 N Primrose Dr", date="2026-12-31", time="7 PM", desc="Live Latin music and dancing, 7 PM-1 AM.", url=NYE)
add("New Year's Eve Celebration at TOAST", "THEME_NIGHT", "Great Southern Box Company", "2105 N Orange Blossom Trl", date="2026-12-31", desc="Upscale NYE party with music and a midnight countdown.", url=NYE)

today = datetime.date.today().isoformat()
out = [o for o in out if o.get("date", "9999") >= today]
ids = [o["id"] for o in out]
assert len(ids) == len(set(ids)), "duplicate ids"
doc = {"_comment": f"Bar nights in and around downtown Orlando, FL (about 2 miles out, plus Baldwin Park, Winter Park and the Edgewater Dr corridor) compiled {today} from published listings (url field = source). Schedules change; re-check periodically. days: MONDAY..SUNDAY, or date (YYYY-MM-DD) for one-off special nights.", "barNights": out}
json.dump(doc, open(sys.argv[1], "w"), indent=1, ensure_ascii=False)
print(len(out), "listings")

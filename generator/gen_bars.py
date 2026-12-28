import json, re, sys
GWD="https://denvertrivia.zone/host/geeks-who-drink/"
FK="https://findkaraoke.net/denver"
OUT="https://outxout.com/events/denver-co"
HT="https://hitthetown.app/denver/live-music-nights/"
D=dict(Mon="MONDAY",Tue="TUESDAY",Wed="WEDNESDAY",Thu="THURSDAY",Fri="FRIDAY",Sat="SATURDAY",Sun="SUNDAY")
ALL=list(D.values())
def t(s):
    if not s: return None
    m=re.match(r"(\d+)(?::(\d+))?\s*(AM|PM)",s); h=int(m[1])%12+(12 if m[3]=="PM" else 0); return f"{h:02d}:{int(m[2] or 0):02d}"
def slug(s): return re.sub(r"[^a-z0-9]+","-",s.lower()).strip("-")
out=[]
def add(title,cat,venue,addr,city,days=None,time=None,desc=None,price=None,url=None,date=None,idx="",starts=None,ends=None,weeks=None):
    o=dict(id=slug(f"{cat}-{venue}-{idx or (date or '-'.join(days or []))}"),title=title,category=cat,venue=venue,address=addr,city=city,startTime=t(time),description=desc,price=price,url=url,verified=True)
    if starts: o["startsOn"]=starts
    if weeks: o["weeksOfMonth"]=weeks
    if ends: o["endsOn"]=ends
    if date: o["date"]=date
    else: o["days"]=days
    out.append(o)
gwd="""4 Noses Brewing|Tue|6:30 PM|4040 Dahlia St|Denver
4 Noses Brewing (Broomfield)|Mon|6:30 PM|8855 W 116th Cir #4|Broomfield
Abbott & Wallace Distilling|Thu|6:30 PM|350 Terry St Ste 120|Longmont
Alpha Charlie's Tap & Tavern|Tue|7:00 PM|6631 S Peoria St|Centennial
Arvada Beer Garden|Wed|7:00 PM|9258 58th Pl|Arvada
Atomic Cowboy – Centennial|Thu|6:00 PM|8271 S Quebec St|Centennial
Atomic Cowboy – Colfax|Tue|7:30 PM|3237 E Colfax Ave|Denver
Atomic Cowboy – Golden|Tue|7:00 PM|1100 Washington Ave Suite 102|Golden
Atomic Cowboy – South Broadway|Mon|7:30 PM|141 S Broadway|Denver
Backcountry Pizza and Taphouse|Wed|7:00 PM|2319 Arapahoe Ave|Boulder
Barfly|Mon|7:00 PM|4255 W Colfax Ave Suite A|Denver
Denver Beer Co. – Lowry|Wed|6:30 PM|7070 E Lowry Blvd|Denver
Denver Beer Co. – Olde Town Arvada|Thu|8:00 PM|5768 Olde Wadsworth Blvd|Arvada
Dillinger's|Mon|7:00 PM|1202 Centaur Village Dr|Lafayette
Full Frame Beer|Mon|7:00 PM|1139 20th St|Denver
Glass Half Full – Alamo Littleton|Tue,Wed|7:00 PM|7301 S Santa Fe Dr|Littleton
Gravity Brewing|Wed|6:30 PM|1150 Pine St Unit B|Louisville
Green Valley Ranch Beer Garden|Tue|7:00 PM|4995 Argonne St|Denver
Greg's Kitchen & Taphouse|Tue|7:30 PM|4433 W 29th Ave #102|Denver
Landlocked Ales|Wed|7:00 PM|3225 S Wadsworth Blvd|Lakewood
Liquid Mechanics Brewing|Wed|6:30 PM|297 U.S. 287 #100|Lafayette
Lot One|Tue|6:00 PM|13730 W 85th Dr Ste 101|Arvada
Lowry Beer Garden|Tue|7:00 PM|7577 E Academy Blvd|Denver
Max Taps Co. – Highlands Ranch|Tue|7:00 PM|2680 E County Line Rd A|Highlands Ranch
Origins Sports Bar & Grill|Wed|7:00 PM|266 S Downing St Unit B|Denver
Pandora's Box|Mon,Wed|7:00 PM|8905 Westminster Blvd|Westminster
Parkway Food Hall|Wed|7:00 PM|700 Ken Pratt Blvd Suite 200|Longmont
Rooftop Social|Wed|7:00 PM|3560 Brighton Blvd|Denver
Rustic Nomads|Wed|7:00 PM|11405 E Briarwood Ave|Englewood
Snowpack Taproom|Tue|7:00 PM|27175 Main St|Conifer
Spangalang Brewery|Thu|6:00 PM|2736 Welton St #102|Denver
The Golden Mill|Wed|6:30 PM|1012 Ford St|Golden
The Irish Rover|Wed|7:00 PM|54 S Broadway|Denver
Wild Blue Yonder Brewing Co.|Tue|7:00 PM|519 Wilcox St|Castle Rock
Wild Corgi Pub|Tue|7:30 PM|1223 E 13th Ave|Denver
Wild Provisions Beer Project|Thu|6:30 PM|2209 Central Ave|Boulder
Zuni Street Brewing|Tue|7:00 PM|2355 W 29th Ave|Denver"""
for l in gwd.splitlines():
    v,d,tm,a,c=l.split("|")
    add("Geeks Who Drink Trivia","TRIVIA",v,a,c,[D[x] for x in d.split(",")],tm,"Weekly pub quiz, teams welcome.","Free",GWD)
kar="""#VYBE|Mon,Wed||1027 N Broadway|Denver
Alibi's Bar & Grill|Fri|9 PM|7983 S Broadway|Littleton
Balloon Inn|Fri,Sat|9 PM|6440 Wadsworth Bypass|Arvada
Broadway's Shot Spot|Tue,Wed,Thu,Fri,Sat|9 PM|4011 S Broadway|Englewood
Goosetown Tavern BBQ|Thu|8 PM|3242 E Colfax Ave|Denver
Hamburger Mary's Denver|Thu|7 PM|1336 E 17th Ave|Denver
Landero's Bar|Wed,Thu|5 PM|1885 S Federal Blvd|Denver
Landero's Bar|Fri,Sat,Sun|3 PM|1885 S Federal Blvd|Denver
Lion's Lair|Sun|10 PM|2022 E Colfax Ave|Denver
Meadowlark Bar|Tue||2701 Larimer St|Denver
Mirage Sports Bar|Fri|9 PM|8340 W Coal Mine Ave|Littleton
Misfits Sports Bar and Grill|Wed|9 PM|11475 W Colfax Ave|Lakewood
Mozart's Denver|Thu,Sun|8 PM|1417 Krameria St|Denver
Noonan's Sports Bar & Grill|Tue||13521 E Iliff Ave|Aurora
Park Center Lounge|ALL||12011 N Pecos St|Westminster
Punch Bowl Social|Fri|9 PM|65 Broadway|Denver
Rare Karaoke Cafe|Tue,Wed,Thu,Fri,Sat,Sun|6 PM|9535 Park Meadows Dr|Lone Tree
Rumours Karaoke Cafe|Mon,Tue,Wed,Thu,Fri,Sun|6 PM|450 E 17th Ave #110|Denver
Rumours Karaoke Cafe|Sat|4 PM|450 E 17th Ave #110|Denver
Skylark Lounge (Alley Cat Karaoke)|Wed|9 PM|140 S Broadway|Denver
Sobo 151 Bar & Grill|Thu,Sat|9:30 PM|151 S Broadway|Denver
Spangalang Brewery|Sun|4 PM|2736 Welton St|Denver
SportyPickle|Fri|8 PM|8640 S Peoria St|Englewood
Star Bar|Tue,Thu|9 PM|2137 Larimer St|Denver
Stardust Lounge|Thu,Sat|8 PM|5205 Marshall St|Arvada
Tavern On 26th|Tue,Wed,Thu,Fri,Sat,Sun|9 PM|10040 W 26th Ave|Lakewood
The Bar Car|Thu|8 PM|819 Colorado Blvd|Denver
The Bar Car|Sat|9 PM|819 Colorado Blvd|Denver
The Glenn Bar & Grill|Thu|7 PM|11140 Irma Dr|Northglenn
Western Sky Bar & Taproom|Fri|7 PM|4361 S Broadway|Englewood
Whispers On Havana|ALL|7 PM|1535 S Havana St|Aurora
X BAR (Karaoke & Tequila Tuesdays)|Mon,Tue|9 PM|629 E Colfax Ave|Denver
Charlie's Denver (Legendary-Oke)|Tue|9:30 PM|900 E Colfax Ave|Denver"""
for i,l in enumerate(kar.splitlines()):
    v,d,tm,a,c=l.split("|")
    days=ALL if d=="ALL" else [D[x] for x in d.split(",")]
    add("Karaoke Night","KARAOKE",v,a,c,days,tm or None,"Open karaoke night."+("" if tm else " Start time not published; check with the bar."),None,FK,idx=str(i))
theme=[("Mary's Drag Bingo","THEME_NIGHT","Hamburger Mary's Denver","1336 E 17th Ave","Denver",["WEDNESDAY"],"7 PM","Drag queen hosted bingo. Reservations: 303-993-5812.",None,OUT),
("Balls & Babes Drag Bingo","THEME_NIGHT","Charlie's Denver","900 E Colfax Ave","Denver",["WEDNESDAY"],"8 PM","Bingo hosted by drag performers, prizes and drink specials.",None,OUT),
("Taco 2's Day","THEME_NIGHT","Charlie's Denver","900 E Colfax Ave","Denver",["TUESDAY"],"8 PM","$2 tacos and drink specials.",None,OUT),
("2-Step & Line Dancing","THEME_NIGHT","Charlie's Denver","900 E Colfax Ave","Denver",["MONDAY","THURSDAY","SATURDAY"],"5 PM","Country two-step and line dancing under the disco boots.","Free",OUT),
("Drag Bingo on the Patio","THEME_NIGHT","Champagne Tiger","601 E Colfax Ave","Denver",["THURSDAY"],"7 PM","Drag bingo; cancelled if it rains.","$5 card packs",OUT),
("18+ Tracks Thursdays","THEME_NIGHT","Tracks","3500 Walnut St","Denver",["THURSDAY"],"9 PM","Weekly 18+ dance night.",None,OUT),
("Big Gay Trivia","TRIVIA","Buddies Denver","504 E Colfax Ave","Denver",["WEDNESDAY"],"7 PM","Weekly trivia night.",None,OUT),
("Trivia with Brittany Blaze","TRIVIA","Hamburger Mary's Denver","1336 E 17th Ave","Denver",["TUESDAY"],"7 PM","Drag-hosted trivia.",None,OUT),
("Dueling Pianos","LIVE_MUSIC","Fortissimo Denver","","Denver",["THURSDAY","FRIDAY","SATURDAY"],"8 PM","Request-driven dueling piano show.",None,HT),
("Bourbon & Bluegrass","LIVE_MUSIC","Seven Grand","","Denver",["WEDNESDAY"],"8:30 PM","Bluegrass night at the whiskey bar.",None,HT),
("Jazz Night","LIVE_MUSIC","Seven Grand","","Denver",["THURSDAY"],"8:30 PM","Live jazz.",None,HT),
("Wednesday Jazz Jam","LIVE_MUSIC","Roxy on Broadway","","Denver",["WEDNESDAY"],"7 PM","Open jazz jam session.",None,HT),
("Monday Jazz","LIVE_MUSIC","Herb's Hideout","","Denver",["MONDAY"],"9 PM","Live jazz.",None,HT),
]
for i,x in enumerate(theme): add(*x[:5],days=x[5],time=x[6],desc=x[7],price=x[8],url=x[9],idx=str(i))
add("Ugly Sweater Bar Crawl","THEME_NIGHT","The Passport (check-in)","1437 Market St","Denver",time="12 PM",desc="Holiday bar crawl through downtown bars. Check-in 12 to 4 PM.",price="From $11.99",url="https://app.discotech.me/events/38322921-denver-ugly-sweater-bar-crawl-2026-at-bar-crawls",date="2026-12-12",idx="ugly-sweater-2026-12-12")
add("SantaCon Bar Crawl","THEME_NIGHT","The Passport (check-in)","1437 Market St","Denver",time="12 PM",desc="Santa-costume bar crawl, 12 to 8 PM. Check-in 12 to 4 PM.",price=None,url="https://www.eventbrite.com/e/1988196143185/",date="2026-12-12",idx="santacon-2026-12-12")
add("New Year's Eve Party","THEME_NIGHT","Federales RiNo","2901 Larimer St","Denver",time="9 PM",desc="Neon Disco NYE party until last call. Presale and first two ticket tiers are sold out.",price="$123",url="https://www.eventbrite.com/e/2004328491473/",date="2026-12-31")

DR="https://denverite.com/2026/12/04/denver-holiday-pop-up-bars-2026/"
DO="https://do303.com/"
WD=["MONDAY","TUESDAY","WEDNESDAY","THURSDAY","FRIDAY","SATURDAY","SUNDAY"]
def dd(x): return [D[d] for d in x.split(",")]
pop=[("Ay Papi","248 Detroit St","Tropical holiday pop-up","Mon,Tue,Wed,Thu,Fri,Sat,Sun","3 PM","3 PM to midnight Mon-Thu, to 1 AM Fri-Sat, 1 PM to midnight Sun"),
("Adrift Tiki Bar","218 S Broadway","Snowy tiki holiday pop-up","Tue,Wed,Thu,Fri,Sat","5 PM","5-10 PM Tue-Thu, 4-11 PM Fri-Sat"),
("Rare Bird at Halcyon","245 Columbine St","Alpine ski chalet pop-up in Cherry Creek North","Mon,Tue,Wed,Thu,Fri,Sat,Sun","4 PM","4-10 PM Mon-Thu, 3-10 PM Fri-Sun"),
("Ace Eat Serve","501 E 17th Ave","Snowy mountain patio holiday pop-up","Tue,Wed,Thu,Fri,Sat,Sun","4 PM","4-10 PM Tue-Thu, 4-11 PM Fri, 9 AM-11 PM Sat, 9 AM-3 PM Sun"),
("Peaks Lounge (Hyatt Regency, 27th floor)","650 15th St","Alpine lodge holiday pop-up","Tue,Wed,Thu,Fri,Sat,Sun","4 PM","Same hours as Ace Eat Serve"),
("54thirty","1475 California St","Rooftop winter wonderland","Mon,Tue,Wed,Thu,Fri,Sat,Sun","2 PM","2-10:30 PM Mon-Thu, noon-11 PM Fri-Sat, noon-8 PM Sun"),
("Semiprecious (Gift Horse pop-up)","2839 W 44th Ave","European mountain chalet pop-up in Sunnyside","Mon,Tue,Wed,Thu,Fri,Sat,Sun","4 PM","4 PM-midnight Mon-Thu, to 1 AM Fri-Sat, 2-10 PM Sun"),
("BurnDown","476 S Broadway","Lights, garland and snowmen","Wed,Thu,Fri,Sat","4 PM","From 4 PM Wed-Sat"),
("Kimpton Monaco Denver","1717 Champa St","A Christmas Carol themed bar","Tue,Wed,Thu,Fri,Sat","5 PM","5-9 PM Tue-Sat"),
("Steuben's","523 E 17th Ave","Vintage 'Home for the Holidays' Christmas bar","Mon,Tue,Wed,Thu,Fri,Sat,Sun","11 AM","11 AM-10 PM most days, later Fri-Sat"),
("Miracle at Denver Union Station","1701 Wynkoop St","The Miracle Christmas cocktail pop-up","Mon,Tue,Wed,Thu,Fri,Sat,Sun","4 PM","4 PM-midnight Mon-Sat, noon-8 PM Sun"),
("Tony Tenderonis","1937 Market St","Lights, candy canes and a snow machine","Mon,Tue,Wed,Thu,Fri,Sat,Sun","4 PM","4 PM-midnight weekdays, to 2 AM weekends"),
("Poka Lola Social Club","1850 Wazee St","Christmas wonderland bar","Mon,Tue,Wed,Thu,Fri,Sat,Sun","4 PM","4-10 PM Sun-Wed, later Thu-Sat"),
("Death & Co.","1280 25th St","Vintage-inspired holiday bar","Mon,Tue,Wed,Thu,Fri,Sat,Sun","3 PM","3-11 PM Sun-Thu, to 12:30 AM Fri-Sat"),
("American Lore","3965 Tennyson St","Western holiday theme","Tue,Wed,Thu,Fri,Sat,Sun","12 PM","Noon-10 PM Tue-Thu, 10 AM-midnight Fri-Sat, 10 AM-10 PM Sun"),
("Los Chingones RiNo","2463 Larimer St","Mistletoe and margaritas","Mon,Tue,Wed,Thu,Fri,Sat,Sun","5 PM","5-10 PM Mon-Thu, 4-10 PM Fri-Sun"),
("Señor Bear","3301 Tejon St","Polar Express train theme","Mon,Tue,Wed,Thu,Fri,Sat,Sun","3 PM","3-9 PM Mon-Thu, 3-10 PM Fri-Sat, 10 AM-9 PM Sun"),
("HashTag Downtown","1125 17th St","Grinch-themed rooftop","Mon,Tue,Wed,Thu,Fri,Sat,Sun","5 PM","5-10 PM Mon-Thu, 4-10 PM Fri-Sun")]
for i,(v,a,th,days,tm,hrs) in enumerate(pop):
    add("Holiday Pop-Up Bar","THEME_NIGHT",v,a,"Denver",dd(days),tm,f"{th}. Hours: {hrs}. Runs through the holiday season (end date not published; assumed Dec 31).",None,DR,idx=f"pop{i}",starts="2026-11-20",ends="2026-12-31")
add("Jingle Bar Christmas Dance Party","THEME_NIGHT","Club Vinyl","1082 Broadway","Denver",["FRIDAY","SATURDAY"],"9 PM","Christmas-classics dance party; sessions at 5, 7 and 9 PM most Fridays and Saturdays.","$17",DR,idx="jingle",starts="2026-11-20",ends="2026-12-31")
for d in ["2026-12-10","2026-12-12","2026-12-17","2026-12-18","2026-12-19"]:
    add("Holiday Vinyl Listening Session","THEME_NIGHT","Populus","240 14th St","Denver",time="6 PM",desc="Vinyl listening with sake and tea; sessions 6-8 PM and 8-10 PM.",url=DR,date=d,idx="populus-"+d)
one=[("Throwback Friday: Aretha Franklin","LIVE_MUSIC","Dazzle","2026-12-11"),
("Red Hot Chili Peppers, No Doubt & Aquabats Tributes","LIVE_MUSIC","Federal Theatre","2026-12-11"),
("Reprise: Recreating Iconic Phish Shows","LIVE_MUSIC","Ophelia's Electric Soapbox","2026-12-11"),
("Reprise: Recreating Iconic Phish Shows","LIVE_MUSIC","Ophelia's Electric Soapbox","2026-12-12"),
("Depeche Mode, Psychedelic Furs & New Order Tributes","LIVE_MUSIC","Oriental Theater","2026-12-12"),
("Taylor Fest","THEME_NIGHT","Bluebird Theater","2026-12-12"),
("HoliSLAY: The Queer Cabaret","THEME_NIGHT","Meow Wolf Convergence Station","2026-12-18"),
("HoliSLAY: The Queer Cabaret","THEME_NIGHT","Meow Wolf Convergence Station","2026-12-19"),
("Club Slayyy: Hyperpop Night","THEME_NIGHT","Ophelia's Electric Soapbox","2026-12-26"),
("Golden Era Rave: NYE Ball Drop (2010s EDM)","THEME_NIGHT","Bluebird Theater","2026-12-31")]
for i,(ti,c,v,d) in enumerate(one):
    add(ti,c,v,None,"Denver",desc="Start time not published; check the venue.",url=DO,date=d,idx=f"do{i}")
add("Carousel: Enter 2027 Through A Weird Door","THEME_NIGHT","Meow Wolf Convergence Station","1338 1st St","Denver",time="8 PM",desc="New Year's Eve party. Doors 8 PM, 21+.",price="$71.75",url=DO,date="2026-12-31",idx="mwnye")
for ti,v,tm in [("Open Mic Comedy Night","Lion's Lair",None),("Denver Comedy Open Mic","Denver Comedy Underground",None)]:
    add(ti,"THEME_NIGHT",v,None,"Denver",["MONDAY"],tm,"Weekly comedy open mic. Start time not published.",None,DO,idx="mon")
add("Team Trivia","TRIVIA","Bar 404",None,"Denver",["MONDAY"],None,"Weekly team trivia. Start time not published.",None,DO,idx="mon")
IR="https://www.theirishroverpub.com/upcoming-events"
add("Jeopardy Bar League Trivia","TRIVIA","The Irish Rover","54 S Broadway","Denver",["MONDAY"],"7 PM","Jeopardy-style trivia, 7-9 PM. Confirmed on the bar's own events page.","Free",IR,idx="ir-mon")
add("South Broadway Krampus Crawl","THEME_NIGHT","The Irish Rover","54 S Broadway","Denver",time="9 PM",desc="Krampus-themed South Broadway bar crawl; DJ at 9 PM and $10 pizzas all day. Tickets via the bar's Instagram.",url=IR,date="2026-12-12",idx="krampus")
add("Geeks Who Drink Trivia","TRIVIA","The Fainting Goat Pub","846 Broadway","Denver",["TUESDAY"],"7 PM","Weekly Geeks Who Drink pub quiz, 7-9 PM. Confirmed on the bar's own events page and the Geeks Who Drink venue page.","Free","https://thefaintinggoatdenver.com/denver-the-fainting-goat-events",idx="fgoat")
# TriviaNearMe (updated 2026-12-08) is the most complete trivia list. It replaces the older
# denvertrivia.zone entries for the same venue; bar-confirmed entries (Irish Rover, Fainting Goat) are kept as-is.
TNM="https://trivianearme.net/denver"
import os as _os
_tnm=[l.split("|") for l in open(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)),"tnm.txt"),encoding="utf-8").read().splitlines() if l.strip()]
_tnm=[l+[""]*(6-len(l)) for l in _tnm]  # optional 6th field: weeks of the month, e.g. 2,4
_tnm_addr={re.sub(r"[^0-9a-z]","",l[4].lower().split(" suite")[0].split(" #")[0].split(" unit")[0]) for l in _tnm}
def _ak(a): return re.sub(r"[^0-9a-z]","",(a or "").lower().split(" suite")[0].split(" #")[0].split(" unit")[0])
out[:]=[o for o in out if not (o["url"]==GWD and _ak(o["address"]) in _tnm_addr)]
_WK={"1":"1st","2":"2nd","3":"3rd","4":"4th","5":"5th"}
for i,(v,d,tm,host,a,w) in enumerate(_tnm):
    title=(host if host.endswith("Trivia") else f"{host} Trivia") if host else "Trivia Night"
    add(title,"TRIVIA",v,a,"Denver",[D[x] for x in d.split(",")],tm or None,("Bar trivia on the "+" and ".join(_WK[x] for x in w.split(","))+" "+D[d].capitalize()+" of the month." if w else "Weekly bar trivia.")+("" if tm else " Start time not published; check with the bar."),"Free",TNM,idx=f"tnm{i}",weeks=[int(x) for x in w.split(",")] if w else None,
        starts="2027-01-13" if v=="Bierstadt Lagerhaus" else None)  # Volo Bar Games holds the slot until then
# Recurring live music, jams and open mics (free or low-cover), replaces older duplicates
out[:]=[o for o in out if not (o["category"]=="LIVE_MUSIC" and o["venue"] in ("Herb's Hideout","Roxy on Broadway","Seven Grand") and o["url"]==HT and o["title"]!="Bourbon & Bluegrass")]
for i,l in enumerate(open(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)),"music.txt"),encoding="utf-8").read().splitlines()):
    if not l.strip(): continue
    v,ti,d,tm,a,desc,u,w=l.split("|")
    days=ALL if d=="ALL" else [D[x] for x in d.split(",")]
    add(ti,"LIVE_MUSIC",v,a,"Denver",days,tm or None,desc,None,u,idx=f"mus{i}",weeks=[int(x) for x in w.split(",")] if w else None)
# Weekly refresh 2026-12-14: new weekly theme nights (outxout), dated specials (do303, bar sites, NYE roundup)
add("Undie Mondays","THEME_NIGHT","Charlie's Denver","900 E Colfax Ave","Denver",["MONDAY"],"8 PM","Weekly underwear party night.",None,OUT,idx="undie")
add("Balls In Hand Pool Tournament","THEME_NIGHT","Charlie's Denver","900 E Colfax Ave","Denver",["WEDNESDAY"],"6 PM","Weekly pool tournament.","$5 buy-in",OUT,idx="pool")
add("Irish New Year's Party","THEME_NIGHT","The Irish Rover","54 S Broadway","Denver",time="3 PM",desc="NYE party 3 PM to 2 AM with an Irish-time midnight toast at 5 PM. Family friendly until 8 PM, then 21+.",price="No cover",url=IR,date="2026-12-31",idx="ir-nye")
D3="https://do303.com/events/"
D3T={"2027-01-01":"9 PM","2027-01-02":"10 PM","2027-01-15":"9 PM","2027-01-16":"8 PM","2027-01-19":"8 PM","2027-01-23":"6:30 PM"}  # start times published on do303
for ti,c,v,d,path in [("Holiday Party & Bird Trivia","TRIVIA","The Rayback Collective","2026-12-14","2026/12/14/holiday-party-bird-trivia-tickets"),
("Sarah Hester Ross: A C*nty Christmas","THEME_NIGHT","The Clocktower Cabaret","2026-12-14","2026/12/14/sarah-hester-ross-c-nty-christmas-tickets"),
("Alt Rock Queens of the 90's: Cranberries, Alanis & Garbage Tributes","LIVE_MUSIC","Federal Theatre","2026-12-18","2026/12/18/alt-rock-queens-of-the-90-s-tributes-to-the-cranberries-alanis-morissette-and-garbage-tickets"),
("MTV Unplugged Tribute Show feat. TEN","LIVE_MUSIC","Lost Lake Lounge","2026-12-19","2026/12/19/mtv-unplugged-tribute-show-feat-ten-w-soul-in-the-water-lounge-fly-hatrick-tickets"),
("Race into 2027: NYE Party","THEME_NIGHT","F1 Arcade","2026-12-31","2026/12/31/race-into-2027-nye-party-tickets"),
("Open House feat. Housewife","THEME_NIGHT","Larimer Lounge","2027-01-01","2027/1/1/open-house-feat-housewife-w-james-grebb-outlier-tickets"),
("Decadence Recovery Party: Peekaboo","THEME_NIGHT","The Church Nightclub","2027-01-02","2027/1/2/decadence-recovery-party-peekaboo-tickets"),
("The Taylor Party: Taylor Swift Night","THEME_NIGHT","Ophelia's Electric Soapbox","2027-01-15","2027/1/15/the-taylor-party-taylor-swift-night-tickets"),
("Ten Years Gone: A Led Zeppelin Tribute","LIVE_MUSIC","Ophelia's Electric Soapbox","2027-01-16","2027/1/16/ten-years-gone-a-led-zeppelin-tribute-tickets")]:
    add(ti,c,v,None,"Denver",time=D3T.get(d),desc="Buy tickets through the listing." if d in D3T else "Start time not published; check the venue.",url=D3+path,date=d,idx="d3-"+d)
NYE="https://newyearspartydenver.com/denver-new-years-eve-parties-2026/"
for v,a,tm,pr,extra in [("#VYBE","1027 N Broadway","6 PM","From $12.51","The Red Ball. 21+."),
("Nocturne Jazz & Supper Club","1330 27th St","6 PM","$120 to $342","Early seating 6 PM, late seating 9 PM. Early bar seats are sold out. 21+."),
("Decadence Colorado (Convention Center)","700 14th St","6 PM","From $235.17","Large electronic music festival, Dec 30 and 31. 18+."),
("FIRE at the ART Hotel","1201 Broadway","7 PM","$12.51","Martini and sparkling party, 7 PM to midnight. 21+."),
("Broderick","1080 S Gaylord St","7 PM","From $87.21","Masquerade party."),
("The Clocktower Cabaret","1601 Arapahoe St","7 PM","$145","Burlesque show at 7 PM; the 10 PM show is sold out. 21+."),
("Skihouse (Countdown Crawl check-in)","2719 Larimer St","7 PM","$39.11 to $97.73","Bar crawl with check-in 7 to 10 PM. 21+."),
("ViewHouse Ballpark","2015 Market St","8 PM","$32.64 to $85.39","Top price includes five drink tickets. 21+."),
("Cooper Lounge (Union Station)","1701 Wynkoop St","8 PM","$244","Masquerade with unlimited cocktails."),
("Tapster LoHi","3200 Tejon St","8 PM","Free entry","Optional drink package $71.21."),
("Improper City","3201 Walnut St","8 PM","$39.19","Black light party."),
("NOVEL RiNo","1350 40th St","8 PM","$71.21","Black tie party. 21+."),
("The Ritz-Carlton (White Rose Gala)","1881 Curtis St","8 PM","From $130","Gatsby-style gala. 21+."),
("The Brown Palace","321 17th St","8 PM","$113","Through the Decades party. 21+."),
("Sheraton Denver Downtown","1550 Court Pl","8 PM","$167.37","Cocktail party, advance tickets only. 21+."),
("The Jacquard","222 Milwaukee St","8 PM","$353.98","Black tie champagne gala, doors 7:30 PM. 21+."),
("Ophelia's Electric Soapbox","1215 20th St","8 PM","$35.10","Bearracuda NYE, doors 8 PM. 21+."),
("Tracks","3500 Walnut St","8 PM","From $25","DJ Nick Stracener, Roxxxy Andrews and a midnight cash balloon drop. 18+."),
("Federal Theatre","3830 N Federal Blvd","8:30 PM","$55.82","Sapphic Soiree. $65 on the day. 21+."),
("Avanti Food & Beverage","3200 N Pecos St","8:30 PM","$135.23","21+."),
("Halcyon","245 Columbine St","9 PM","From $175","Midnight Fever party. 21+."),
("Union Station Great Hall","1701 Wynkoop St","9 PM","Free with RSVP","Midnight in the Great Hall. All ages."),
("Punch Bowl Social","65 Broadway","9 PM","$33.27","Midnight Rodeo. 21+."),
("Bar Red","437 W Colfax Ave","9 PM","$28.52","DJ Eclipse."),
("NATIV","1612 Wazee St","9 PM","$28.52",""),
("Club Vinyl","1082 Broadway","9 PM","$24.95","Time Machine: 80s, 90s and 2000s. 21+."),
("The Church Nightclub (Desi Glam)","1160 Lincoln St","9 PM","From $39.17","Desi Glam NYE. 21+."),
("The Marquis",None,"9:30 PM","$41.75","Gimme Gimme Disco. Doors 9:30 PM, show 10 PM. 18+."),
("The Church Nightclub","1160 Lincoln St","10 PM","$39.95","Eli & Fur. Doors 10 PM. 21+."),
("Summit",None,"9 PM","From $35","Emo Nite. 21+."),
("HQ",None,"9 PM","$27.25","Blucifer's Rodeo. 18+."),
("Que Bueno Suerte",None,"9 PM","$33.85 to $39.19","Salsa and bachata party."),
("Bar Standard",None,"9 PM","From $28.55","Gettoblaster b2b J.Phlip. 21+.")]:
    add("New Year's Eve Party","THEME_NIGHT",v,a,"Denver",time=tm,desc=("New Year's Eve party. "+extra).strip()+" Prices include fees where listed.",price=pr,url=NYE,date="2026-12-31",idx="nye-"+slug(v))
# Weekly refresh 2026-12-21: more weekly LGBTQ+ bar nights (outxout), holiday-week specials, NYE bar crawls (discotech), January tribute nights (do303)
for ti,v,a,d,tm,desc,pr,u in [("Vogue Femme Class","Charlie's Denver","900 E Colfax Ave","TUESDAY","7 PM","Weekly vogue femme dance class at the bar.","Free","https://outxout.com/event/vogue-femme-class-denver-20261222"),
("Pool Tournament Thursday","Buddies Denver","504 E Colfax Ave","THURSDAY","7 PM","Weekly pool tournament, 7 to 11 PM.",None,"https://outxout.com/event/pool-tournament-thursday-denver-20261224"),
("Saturday Beer Bust","Charlie's Denver","900 E Colfax Ave","SATURDAY","5 PM","Weekly Saturday beer bust.",None,"https://outxout.com/event/saturday-beer-bust-denver-20261226"),
("SINsation Saturdays","Charlie's Denver","900 E Colfax Ave","SATURDAY","10 PM","Saturday night drag show with Sapphire Staxxx Bloomee.",None,"https://outxout.com/event/sinsation-saturdays-with-sap-denver-20261226"),
("Tracks Saturdays","Tracks","3500 Walnut St","SATURDAY","9 PM","Weekly Saturday dance night.",None,"https://outxout.com/event/tracks-saturdays-denver-20261226"),
("Perreo Sundays","Charlie's Denver","900 E Colfax Ave","SUNDAY","2 PM","Weekly reggaeton and Latin dance party.",None,"https://outxout.com/event/perreo-sundays-denver-20261227")]:
    add(ti,"THEME_NIGHT",v,a,"Denver",[d],tm,desc,pr,u,idx="w1221-"+slug(ti))
for ti,v,a,d,tm,desc,pr,u in [("Big Drag Energy","Hamburger Mary's Denver","1336 E 17th Ave","2026-12-26","7 PM","Drag show.",None,"https://outxout.com/event/big-drag-energy-denver-20261226"),
("Cellblock M","X BAR","629 E Colfax Ave","2026-12-26","10:30 PM","Late-night theme party.",None,"https://outxout.com/event/cellblock-m-denver-20261226"),
("Denver New Year's Eve Bar Crawl","The Passport (check-in)","1437 Market St","2026-12-31","6 PM","NYE bar crawl through downtown bars, check-in 6 to 9 PM, with an after-party.",None,"https://app.discotech.me/events/38307694-denver-new-years-eve-bar-crawl-2027-at-new-years-eve"),
("Crawl 'Til The Ball Falls NYE Bar Crawl","One Shot Back (check-in)","2134 Curtis St Ste 101","2026-12-31","6 PM","NYE bar crawl; wristband check-in 6 to 11 PM.",None,"https://app.discotech.me/events/38294646-crawl-til-the-ball-falls-denver-nye-bar-crawl-2027-at-bar-crawls")]:
    add(ti,"THEME_NIGHT",v,a,"Denver",time=tm,desc=desc,price=pr,url=u,date=d,idx="s1221-"+slug(ti))
for ti,c,v,d,path in [("NYE feat. MC Davo","THEME_NIGHT","City Hall","2026-12-31","2026/12/31/nye-feat-mc-davo-tickets"),
("Come Back To Earth: Mac Miller Live Band Tribute","LIVE_MUSIC","Ophelia's Electric Soapbox","2027-01-19","2027/1/19/come-back-to-earth-mac-miller-live-band-tribute-tickets"),
("90s Rock Tribute Night: Grunge Lite","LIVE_MUSIC","Ophelia's Electric Soapbox","2027-01-23","2027/1/23/90s-rock-tribute-night-grunge-lite-w-sonic-highways-and-jagged-tickets")]:
    add(ti,c,v,None,"Denver",time=D3T.get(d),desc="Buy tickets through the listing." if d in D3T else "Start time not published; check the venue.",url=D3+path,date=d,idx="d3b-"+slug(ti))
# Weekly refresh 2026-12-28: bar-confirmed weekly nights, drag brunches, Tracks and January specials
FG="https://thefaintinggoatdenver.com/denver-the-fainting-goat-events"
add("Karaoke Night","KARAOKE","The Fainting Goat Pub","846 Broadway","Denver",["FRIDAY"],"9 PM","Karaoke with Elation Entertainment, 9 PM to 1 AM. Confirmed on the bar's own events page.",None,FG,idx="fgoat-kar")
OE="https://outxout.com/event/"
for ti,v,a,ds,tm,desc,pr,u,w in [("Irish Rover Dance Party","The Irish Rover","54 S Broadway",["FRIDAY","SATURDAY"],"9 PM","Weekend dance party, 9 PM to close. Confirmed on the bar's own events page.",None,IR,None),
("Split The G Night","The Irish Rover","54 S Broadway",["THURSDAY"],"3 PM","Weekly Split The G night, 3 PM to close.",None,IR,None),
("Taco Tuesday","The Irish Rover","54 S Broadway",["TUESDAY"],"3 PM","Taco specials, 3 to 10 PM.",None,IR,None),
("Drag Brunch","Hamburger Mary's Denver","1336 E 17th Ave",["SATURDAY","SUNDAY"],"10:30 AM","Drag brunch with shows at 10:30 AM and 1 PM. 21+. Reservations at milehighmarys.com.",None,OE+"drag-brunch-denver-20270102",None),
("Sunday Drag Brunch","Champagne Tiger","601 E Colfax Ave",["SUNDAY"],"10:30 AM","Drag brunch with shows at 10:30 AM, 12:45 PM and 3 PM.","$15 show fee",OE+"champ-sunda-8031c3b6",None),
("Drag Queen Bingo Brunch","Denver Milk Market","1800 Wazee St Suite 100",["SUNDAY"],"11 AM","Drag queen hosted bingo brunch, 11 AM to 1 PM. No reservations needed.",None,OE+"denve-dragq-0a1053e2",None),
("Alternative Line Dance","Charlie's Denver","900 E Colfax Ave",["SATURDAY"],"2 PM","Line dancing to non-country music, 2 to 5 PM.",None,OE+"alternative-line-dance-denver-20270102",None),
("B.O.G.O. Bingo","X BAR","629 E Colfax Ave",["SATURDAY"],"4 PM","Drag-hosted bingo, 4 to 7 PM on the 1st, 3rd and 5th Saturdays. 21+.","Free",OE+"b-o-g-o--bingo-denver-20270102",[1,3,5]),
("Buddies Beer Bust","Buddies Denver","504 E Colfax Ave",["SUNDAY"],"3 PM","Weekly Sunday beer bust, 3 to 7 PM.","$15 per cup",OE+"buddies-beer-bust-denver-20270103",None),
("Strip Poker with J.W.","Denver Eagle","5110 W Colfax Ave",["WEDNESDAY"],"7 PM","Weekly poker night at the gay bar, 7 to 9 PM.",None,OE+"strip-poker-with-j-w-denver-20261230",None)]:
    add(ti,"THEME_NIGHT",v,a,"Denver",ds,tm,desc,pr,u,idx="w1228-"+slug(ti),weeks=w)
TR="https://tracksdenver.com/event/"
LO="https://lodo.com/events/"
CB="Cervantes' Masterpiece Ballroom"
for ti,c,v,a,d,tm,desc,pr,u in [("First Friday: Lesbian Night","THEME_NIGHT","Tracks","3500 Walnut St","2027-01-01","9 PM","Monthly dance night with DJs, 9 PM to 2 AM. 21+.","No cover 9 to 10 PM, then $10",TR+"first-friday-january/"),
("Saturday Jamz: 80s, 90s & Pop2K Party","THEME_NIGHT","Tracks","3500 Walnut St","2027-01-02","9 PM","Throwback dance party with karaoke in the Neon Grotto. 21+.",None,TR+"saturday-jamz-ft-djt/"),
("Ballroom & Vogue Night","THEME_NIGHT","Tracks","3500 Walnut St","2027-01-28","9 PM","Ballroom and vogue night with a main room DJ and karaoke. 18+.","21+ free; 18 to 20 from $5",TR+"18-turn-it-up-thurzdaze-open-to-all/"),
("Stock Show Parade After Party","THEME_NIGHT","McGregor Square",None,"2027-01-07","12 PM","Line dancing lesson 1:30 to 2 PM, music, s'mores and drink specials, noon to 4 PM.",None,"https://venunite.com/events/stock-show-parade-after-party-at-mcgregor-square"),
("New Year, New Buzz: Dry January Bar Crawl","THEME_NIGHT","Pony Up","1808 Blake St","2027-01-16","4 PM","Alcohol-free bar crawl, 4 to 10 PM. Organizer has not confirmed the check-in location yet. 21+.","Free to $15","https://allevents.in/denver/new-year-new-buzz-denver-dry-january-bar-crawl/80001907512318"),
("2000's Rave","THEME_NIGHT",CB,None,"2027-01-08","9 PM","2000s dance party. 16+.",None,LO+"864358"),
("Broadway Rave","THEME_NIGHT","Marquis Theater",None,"2027-01-09","8 PM","Show tunes dance party. Doors 8 PM, show 8:30 PM. 18+.",None,LO+"3613820"),
("Club 90s Presents Glee Night","THEME_NIGHT","Summit",None,"2027-01-09","8 PM","Glee-themed dance party. 18+.",None,LO+"3613826"),
("Love in the Club: 2000's Hip Hop & R&B Party","THEME_NIGHT","Ophelia's Electric Soapbox","1215 20th St","2027-01-22","10 PM","2000s hip hop and R&B dance party. 21+.",None,LO+"3859721"),
("Easy Jim (Grateful Dead) & Breadbox (Jerry Garcia Band) Tributes","LIVE_MUSIC",CB,None,"2027-01-09","8 PM","Tribute night.",None,LO+"1828117"),
("Other Brothers: Allman Brothers Tribute","LIVE_MUSIC",CB,None,"2027-01-15","8 PM","Tribute night with Taylor Scott Band.",None,LO+"2508153"),
("Rage Against The Machine & Radiohead Tributes","LIVE_MUSIC",CB,None,"2027-01-23","8 PM","Rally 'Round The Family and Amnesiacs, with a Black Sabbath tribute opening.",None,LO+"2722522")]:
    add(ti,c,v,a,"Denver",time=tm,desc=desc,price=pr,url=u,date=d,idx="s1228-"+slug(ti))
add("Swing Nights Lindy Jam","THEME_NIGHT",CB,None,"Denver",["TUESDAY"],"6 PM","Tuesday swing dance night. Dates listed through January 26.",None,LO+"2294599",idx="lindy",starts="2026-12-29",ends="2027-01-26")
# Drop dated specials and pop-up windows that have already passed (Denver date)
import datetime as _dt
_today=(_dt.datetime.now(_dt.timezone.utc)-_dt.timedelta(hours=7)).date().isoformat()
out[:]=[o for o in out if not (o.get("date") and o["date"]<_today) and not (o.get("endsOn") and o["endsOn"]<_today)]
# Denver proper only (City and County of Denver)
out[:]=[o for o in out if o["city"]=="Denver"]
for o in out:
    if not o["address"]: o["address"]=None
ids=[o["id"] for o in out]; assert len(ids)==len(set(ids)), [i for i in ids if ids.count(i)>1]
json.dump({"_comment":"Bar nights in the City and County of Denver compiled 2026-12-08, refreshed 2026-12-28, from published listings (url field = source). Schedules change; re-check periodically. days: MONDAY..SUNDAY, or date (YYYY-MM-DD) for one-off special nights.","barNights":out},open(sys.argv[1],"w"),indent=1,ensure_ascii=False)
print(len(out))

# Slate for news-image-20261126 — Thursday 26 November 2026.
# Source of truth: ~/workspace/makefun/news-image-20261126/stories.md
# 7 heroes + 10 leads + 27 briefs = 44 stories. Every line carries its true date.
# Regions: Americas 13, Asia 8, Europe 9, Africa 4, Middle East 5, Oceania 1,
# World/Global 4 (= 44). Lead tier shows 13 photo panels; leads 7-10 move into
# the briefs tier as dated one-liners, so briefs = 31 lines and the total is 44.
# FIX PASS 1 (26 Nov ~11:20 WIB): H1 "doubles" -> "rises to 13" (13 vs 9 = +44%,
# not double); H2 "ORDERS" -> "URGES"; H3 deck attributed + "(Wed close)"; M1
# swaps: BoK hikes / Sudan RSF strikes / Malaysia sues Google IN; California
# king tides / OECD-AU debt / Ecuador minister OUT. REGION_TAGS below gives the
# counted region of every story in slate order (heroes 1-7, small leads 1-6,
# briefs 1-31); the legend recounts exactly from these tags. One assignment
# differs from first-listed region in stories.md: "N. Korea expels Swiss envoy"
# is counted under Europe — the expelled party is Switzerland (the story's news
# hook is the Swiss office closure). That assignment is what makes the original
# legend (Asia 6 / Europe 9) and the new legend (Asia 8 / Europe 9) reconcile.
# FREEZE PASS (26 Nov ~20:00 WIB): H1 13 -> 16 dead, 10 still trapped (Thu
# morning police update via CNBC Indonesia + AP syndication); same-region
# swaps: Transneft strike IN (Murmansk OUT), Bangkok refinery fire IN
# (Nvidia-chips explainer OUT), Dell earnings IN (Russell 2000 OUT); B20
# Nikkei corrected to the Thu close (+0.86% to 57,499.16). Counts unchanged.

MASTHEAD = "WORLD NEWS"
DATE_LINE = "THURSDAY 26 NOVEMBER 2026"
SUBHEAD = ("Pongkor toll rises to 16 dead  ·  Kim urges wider tactical-nuclear "
           "deployment  ·  Oil jumps as Hormuz mine claims spread")
COUNT_STRIP = "44 STORIES  ·  7 REGIONS  ·  14 FIELDS  ·  ONE DAY, EVERYWHERE"

# The 14 fields the count strip claims — each is represented by at least one
# story in the slate (L4 enumeration).
FIELDS = ["politics", "markets", "trade", "tech", "space", "sport/culture",
          "disasters", "crime", "labour", "weather", "security/nuclear",
          "energy", "migration", "law/courts"]

# Counted region of every story, in slate order.
REGION_TAGS = [
    "Asia",        # H1 Pongkor
    "Asia",        # H2 Kim
    "Middle East",  # H3 Hormuz
    "Americas",    # H4 Dow
    "World",       # H5 tariffs
    "Americas",    # H6 Macy's
    "Africa",      # H7 Cairo
    "Americas",    # L1 Iowa blast
    "Middle East",  # L2 Netanyahu trial
    "Europe",      # L3 Savasleyka
    "Americas",    # L4 Nvidia
    "Asia",        # L5 Shenzhou-24
    "Oceania",     # L6 Solomons treaty
    "Americas",    # B1 Abrego Garcia
    "Asia",        # B2 Bangladesh
    "Americas",    # B3 Huawei
    "Americas",    # B4 Miss Universe
    "Europe",      # B5 N. Korea expels Swiss envoy (see note above)
    "Middle East",  # B6 Houthis Ras Tanura
    "Middle East",  # B7 Gaza
    "Americas",    # B8 Trump Nvidia trades
    "Americas",    # B9 birthright judge
    "Americas",    # B10 US GDP
    "Africa",      # B11 Nigeria meth
    "Africa",      # B12 Mackenzie
    "Europe",      # B13 Transneft strike (freeze swap, was Murmansk)
    "Europe",      # B14 Russia nuclear satellite
    "Europe",      # B15 UK nuclear inquiry
    "Middle East",  # B16 Lebanon airport
    "Asia",        # B17 Bangkok refinery fire (freeze swap, was Nvidia chips)
    "Americas",    # B18 Microsoft Code Red
    "Americas",    # B19 Dell earnings (freeze swap, was Russell 2000)
    "Asia",        # B20 Asia bounces
    "Asia",        # B21 Bank of Korea hikes (M1 swap)
    "Americas",    # B22 Philadelphia parade
    "Europe",      # B23 Canary migrants
    "Africa",      # B24 Sudan RSF strikes (M1 swap)
    "World",       # B25 riot agent
    "Europe",      # B26 Spain election
    "Europe",      # B27 Andy Taylor
    "Europe",      # B28 EU COP31 overhaul
    "World",       # B29 Nasdaq bear
    "World",       # B30 VIX
    "Asia",        # B31 Malaysia sues Google (M1 swap)
]

# (figure, label) — the 6 verified figures ONLY (stories.md section 4).
NUMBERS = [
    ("DOW 50,182.95", "+0.33% (+164.25) · Wed close"),
    ("S&P 7,182.78", "-0.25%; Nasdaq 23,585.80 -0.62%"),
    ("NVIDIA $149.30", "-3.91% Wed · AA on watch"),
    ("US GDP 4.3%", "Q3 rev. · core PCE 3.3%"),
    ("PONGKOR 16 DEAD", "10 trapped of 26 · Thu"),
    ("CAIRO 31 DEAD", "21 injured · Wed evening (prelim.)"),
]

# (label, count) — all 7 regions, labels must all print.
REGIONS = [
    ("Americas", 13),
    ("Asia", 8),
    ("Europe", 9),
    ("Africa", 4),
    ("Middle East", 5),
    ("Oceania", 1),
    ("World", 4),
]

# Big photo cards: (asset, kicker, headline, deck).
BIG = [
    ("hero-1.jpg", "INDONESIA · DISASTER",
     "PONGKOR TOLL RISES TO 16 DEAD, 10 STILL TRAPPED",
     "Rescuers resume search Thu in flooded Bogor gold mine; "
     "6 of the dead identified. (Thu 26 Nov)"),
    ("hero-2.jpg", "NORTH KOREA · NUCLEAR",
     "KIM URGES WIDER TACTICAL-NUCLEAR DEPLOYMENT",
     "KCNA reports Thu; inspection Wed. “Nuclear capability is now "
     "a reality.” (reported Thu 26 Nov)"),
]

# Wide banner hero: (asset, kicker, headline, deck).
BANNER = ("hero-3.jpg", "STRAIT OF HORMUZ · ENERGY",
          "OIL JUMPS AS HORMUZ MINE CLAIMS SPREAD",
          "Houthis claim Ras Tanura refinery hit; 4 drones intercepted — "
          "hit unconfirmed. Iran says an LNG carrier struck a mine Wed "
          "evening — claims unverified. WTI $84.08 (Wed close). (Thu 26 Nov)")

# Small photo cards, two rows of five: (asset, kicker, headline, deck).
SMALL_ROW_1 = [
    ("hero-4.jpg", "MARKETS",
     "DOW ERASES 1,100-POINT PLUNGE",
     "Closes 50,182.95, +0.33% (Wed close)"),
    ("hero-5.jpg", "TRADE",
     "TRUMP PROPOSES TARIFFS ON 14 PARTNERS",
     "China faces proposed 20% (Wed 25 Nov)"),
    ("hero-6.jpg", "USA · WEATHER",
     "MACY'S 100TH PARADE POSTPONED BY STORM",
     "Moved to Sat 28 Nov, 08:30 ET (due Thu; postponed Wed)"),
    ("hero-7.jpg", "EGYPT · DISASTER",
     "CAIRO TANKER FIRE KILLS 31",
     "31 dead, 21 injured (Wed evening; preliminary)"),
    ("lead-1.jpg", "USA · ARMY",
     "IOWA BLAST A 'HUGE SUCCESS'",
     "68 barrels, EPA lead 0.0 (Wed 25 Nov)"),
]

SMALL_ROW_2 = [
    ("lead-2.jpg", "ISRAEL · TRIAL",
     "JUDGES URGE DROPPING NETANYAHU BRIBERY CASE",
     "Case 4000 unlikely, court says (Wed)"),
    ("lead-3.jpg", "UKRAINE · WAR",
     "UKRAINE SAYS IT HIT AIR BASE, 5 WARPLANES OUT",
     "3 MiG-31s, 2 Su-34s hit (Wed 25 Nov)"),
    ("lead-4.jpg", "TECH · MARKETS",
     "S&P PUTS NVIDIA AA ON DOWNGRADE WATCH",
     "Shares -3.91% to $149.30 (Wed)"),
    ("lead-5.jpg", "SPACE · CHINA",
     "SHENZHOU-24 CREW SETTLES ABOARD TIANGONG",
     "Ali adapts to microgravity (Wed)"),
    ("lead-6.jpg", "OCEANIA · TREATY",
     "SOLOMONS SIGN SECURITY TREATY WITH AUSTRALIA",
     "Canberra primary partner (Wed 25 Nov)"),
]

# Briefs tier: leads 7-10 first, then briefs 1-27. 31 lines, all date-tagged.
BRIEFS = [
    "Abrego Garcia lands in Madrid a free man (Wed 25 Nov)",
    "Bangladesh wage win sparks clashes; ~400 factories shut (Wed 25 Nov)",
    "Huawei convicted in US court on 10 of 12 counts (Tue 24 Nov)",
    "Miss Universe first: a mother takes the crown (Tue 24 Nov)",
    "N. Korea expels Swiss envoy, office closed in 48 hours (Wed 25 Nov)",
    "Houthis claim strike on Ras Tanura refinery; 4 drones stopped (Wed 25 Nov)",
    "Gaza: Hamas security chief killed Tue; 2nd chief reported Wed, unconfirmed",
    "Trump accounts traded Nvidia shares 44+ times in 2026 (Wed 25 Nov)",
    "Second US judge blocks Trump's birthright-citizenship order (Wed 25 Nov)",
    "US Q3 GDP revised up to 4.3%; core PCE 3.3%, Dec hike expected (Wed 25 Nov)",
    "Nigeria seizes $227m of meth, arrests 5 Mexicans (announced Wed 25 Nov)",
    "Kenyan cult leader Mackenzie convicted of new child charges (Wed 25 Nov)",
    "Ukraine says it hit Transneft oil hub and Su-34 airfield (Thu 26 Nov)",
    "Russia may launch nuclear-armed satellite in 60 days, intel says (Wed 25 Nov)",
    "UK to hold inquiry into Cold War nuclear tests (announced Tue 24 Nov)",
    "Lebanon to open second international airport next month (Wed 25 Nov)",
    "Blast and fire at Bangkok refinery; 9 injured, output halted (Thu 26 Nov)",
    "Microsoft declared 'Code Red' after historic Outlook outage (Wed 25 Nov)",
    "Dell revenue doubles to record $54.9bn; AI backlog $132.3bn (Tue 24 Nov)",
    "Asia bounces back Thu: Nikkei +0.86% to 57,499.16; Kospi +0.3% (Thu 26 Nov)",
    "Bank of Korea hikes +25bp to 3.25%; growth forecast up to 3.9% (Thu 26 Nov)",
    "Philadelphia cancels its Thanksgiving parade (Wed 25 Nov)",
    "10,000+ migrants reach Spain's Canary Islands in record Nov (25 Nov)",
    "RSF drone strikes kill 19 civilians in Damazin; Emergency Lawyers (Tue 24 Nov)",
    "Dozens of countries call on Russia to halt alleged riot-agent use (Thu 26 Nov)",
    "Spain heads for snap election on Sun 29 Nov; polls put PP ahead (24 Nov)",
    "Duran Duran guitarist Andy Taylor dies at 65 (died Mon 23 Nov)",
    "EU pushes to overhaul UN climate summits after COP31 collapse (25 Nov)",
    "Nasdaq 100 briefly touched bear-market territory Wed (25 Nov)",
    "VIX soars, up >60% in November; closed 28.29 Wed (25 Nov)",
    "Malaysia sues Google for $146m (RM600m) over YouTube content (Wed 25 Nov)",
]

# (trap claim, correct date) — the 7 DATE CHECK traps (stories.md section 6).
DATE_CHECK = [
    ("'Iowa blast set for today'", "happened Wed 25 Nov, 09:00 CST"),
    ("'Dow above 50,000 first time'", "first Tue 24 Nov; Wed was 2nd"),
    ("'Trump imposes tariffs'", "PROPOSED Wed 25 Nov; not in force"),
    ("'Huawei convicted'", "verdict Tue 24 Nov, 10 of 12 counts"),
    ("'Miss Universe crowned'", "crowned Tue 24 Nov, San Juan"),
    ("'COP32 talks fail'", "COP31 ended Sun 22 Nov; no COP32 in 2026"),
    ("'Duran Duran guitarist dies'", "died Mon 23 Nov; announced Wed"),
]

FOOTER_1 = ("Sources: Reuters · AP · CNN · WSJ · IBD · Xinhua · BBC Verify · "
            "Euronews — all stories verified 26 Nov 2026 (coverage to ~20:00 WIB).")
FOOTER_2 = ("Images: AI-generated illustrations, not news photographs. "
            "44 stories · 7 regions · 14 fields · Thursday 26 November 2026.")

TOTAL_STORIES = 44

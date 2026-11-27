# Story data for THE FRIDAY LEDGER - make.fun news-image-20261127.
# Every item below was verified against wire copy dated Friday 27 Nov 2026
# during the 03:00 UTC sweep. See news-notes.md for the full audit trail.

REGIONS = [
    ("EUROPE", 4),
    ("ASIA-PACIFIC", 7),
    ("AMERICAS", 4),
    ("AFRICA", 1),
    ("MIDDLE EAST", 3),
    ("OCEANIA", 12),
    ("WORLD", 2),
]

TOTAL_STORIES = 33

STRAPLINE = (
    "Hormuz on edge as mines and missiles rock the Gulf  ·  "
    "A Thanksgiving storm leaves 961,000 Americans in the dark  ·  "
    "New Zealand's coalition falls one seat short"
)

STATS = [
    ("$96.14", "BRENT CRUDE ON FRIDAY, UP 3.9% ON THE WEEK"),
    ("961,000+", "US CUSTOMERS WITHOUT POWER AFTER THE STORM"),
    ("65 OF 130", "SEATS FOR NEW ZEALAND'S RULING COALITION"),
    ("$353BN", "JAPAN'S PROPOSED FIVE-YEAR DEFENCE PLAN"),
    ("$6.95BN", "PHILIPPINES' RECORD OCTOBER TRADE DEFICIT"),
    ("2.9%", "TOKYO CORE INFLATION, A 16-MONTH HIGH"),
]

TIMELINE = [
    ("00:06 UTC", "LONDON - UK car production figures published"),
    ("00:30 UTC", "WASHINGTON - 961,000+ US customers without power"),
    ("08:30 TOKYO", "Core inflation hits 2.9%, a 16-month high"),
    ("FRI AM", "CANBERRA - National Bushfire Outlook launched"),
    ("FRI AM", "WELLINGTON - Final count: coalition one seat short"),
    ("FRI", "BRUSSELS - No second day of EU budget talks"),
]

# scene keys map to drawing routines in draw.py
HEROES = [
    {
        "num": 1,
        "region": "MIDDLE EAST - STRAIT OF HORMUZ",
        "chip": "REPORTED",
        "scene": "oil",
        "headline": "MINES, MISSILES AND $96 OIL",
        "summary": (
            "Iran's IRGC says two tankers struck sea mines near Khasab, "
            "Oman. A projectile hit Saudi's Jazan refinery, killing a "
            "worker. Brent ended the week at $96.14."
        ),
        "source": "Reuters, Friday",
        "pin": (56, 26),
    },
    {
        "num": 2,
        "region": "AMERICAS - US EAST COAST",
        "chip": "REPORTED",
        "scene": "storm",
        "headline": "961,000 HOMES IN THE DARK",
        "summary": (
            "A Thanksgiving nor'easter knocked out power across the "
            "mid-Atlantic. Pennsylvania alone counted 235,000 outages; "
            "440 flights were cancelled, gusts hit 112 kph."
        ),
        "source": "Reuters / AP, Friday",
        "pin": (-85, 39),
    },
    {
        "num": 3,
        "region": "OCEANIA - WELLINGTON",
        "chip": "REPORTED",
        "scene": "parliament",
        "headline": "ONE SEAT SHORT IN WELLINGTON",
        "summary": (
            "New Zealand's final count leaves the ruling coalition on 65 "
            "of 130 seats - one short of a majority. PM Luxon must win "
            "over the centrist Opportunity Party."
        ),
        "source": "Reuters / AAP, Friday",
        "pin": (175, -41),
    },
]

CARDS = [
    {
        "num": 4, "scene": "shield", "chip": None,
        "headline": "JAPAN EYES $353BN DEFENCE PLAN",
        "summary": "56.3tn yen over five years - less than the military sought.",
        "source": "Reuters / Asahi",
        "pin": (136, 38),
    },
    {
        "num": 5, "scene": "chart", "chip": None,
        "headline": "TOKYO INFLATION AT 16-MONTH HIGH",
        "summary": "Core prices up 2.9% in November; case grows for a December hike.",
        "source": "Reuters",
        "pin": (143, 33),
    },
    {
        "num": 6, "scene": "ship", "chip": None,
        "headline": "PHILIPPINES: RECORD $6.95BN TRADE GAP",
        "summary": "Exports and imports both hit all-time highs in October.",
        "source": "Reuters",
        "pin": (121, 14),
    },
    {
        "num": 7, "scene": "ballot", "chip": "FORECAST",
        "headline": "TAIWAN VOTES SATURDAY",
        "summary": "Final campaign day; mayors and county chiefs are elected tomorrow.",
        "source": "Reuters",
        "pin": (123, 27),
    },
    {
        "num": 8, "scene": "eustars", "chip": None,
        "headline": "EU BUDGET SUMMIT ENDS WITHOUT A DEAL",
        "summary": "Friday's talks called off; leaders will try again on 17 December.",
        "source": "Reuters",
        "pin": (2, 50),
    },
    {
        "num": 9, "scene": "gasflame", "chip": None,
        "headline": "AUSTRALIA: KEEP 20% OF GAS AT HOME",
        "summary": "New law forces LNG exporters to supply the home market from 2028.",
        "source": "Reuters",
        "pin": (146, -33),
    },
    {
        "num": 10, "scene": "bushfire", "chip": None,
        "headline": "FLINDERS ISLAND BUSHFIRES",
        "summary": "Catastrophic fires as the outlook warns of a dangerous summer.",
        "source": "AAP",
        "pin": (150, -42),
    },
    {
        "num": 11, "scene": "gaza", "chip": "CLAIM",
        "headline": "16 SCHOOLCHILDREN KILLED IN GAZA",
        "summary": "Gaza health ministry toll from Israeli strikes this month.",
        "source": "Ministry via Firstpost",
        "pin": (34, 31),
    },
    {
        "num": 12, "scene": "parade", "chip": "FORECAST",
        "headline": "MACY'S PARADE MOVES TO SATURDAY",
        "summary": "First weather postponement in the parade's 100-year history.",
        "source": "Reuters / AP",
        "pin": (-73, 41),
    },
    {
        "num": 13, "scene": "letter", "chip": None,
        "headline": "BRITAIN WRITES TO ITS RESERVISTS",
        "summary": "Confirmed Friday: a Cold War-scale call-up of former troops.",
        "source": "UK MoD via Fox News",
        "pin": (-2, 54),
    },
    {
        "num": 14, "scene": "market", "chip": None,
        "headline": "ASIA STOCKS CLIMB, DOLLAR REIGNS",
        "summary": "MSCI Asia-Pacific +0.5%, Nikkei +0.7%, S&P 500 futures +0.8%.",
        "source": "Reuters",
        "pin": (104, 1),
    },
    {
        "num": 15, "scene": "pumpjack", "chip": "FORECAST",
        "headline": "OPEC+ MEETS SUNDAY ON 2027 OUTPUT",
        "summary": "Ministers gather as Hormuz keeps crude near six-week highs.",
        "source": "Reuters",
        "pin": (16, 48),
    },
]

# (number, region-tag, text, source, forecast?)
ALSO = [
    (16, "SEOUL", "Seoul to co-chair next year's ASEAN+3 finance deputies' meetings", "Yonhap", False),
    (17, "SEOUL", "Guesthouse fire in central Seoul kills a man in his 70s", "Yonhap", False),
    (18, "SEOUL", "South Korea's KOSPI rallies 2% in Friday trade", "Reuters", False),
    (19, "LONDON", "UK car output rose 4.8% in October, Friday data shows", "Reuters / SMMT", False),
    (20, "MOMBASA", "Court to rule Friday in Mackenzie manslaughter case", "Reuters", True),
    (21, "WASHINGTON", "Storm remnants threaten further US travel delays on Friday", "Reuters", False),
    (22, "NEW YORK", "Black Friday: Adobe projects $12.9bn US online sales today", "Adobe", True),
    (23, "SYDNEY", "Australians tipped to spend $1.25m a minute over the sales weekend", "AAP", True),
    (24, "MELBOURNE", "Victoria votes Saturday after Friday's final campaign day", "AAP", True),
    (25, "CANBERRA", "Federal parliament wraps up its sitting year", "AAP", False),
    (26, "CANBERRA", "Audit savages Australia's sanctions watchdog over delays", "AAP", False),
    (27, "CANBERRA", "Budget deficit tracking better than expected, October figures show", "AAP", False),
    (28, "MELBOURNE", "North Melbourne chase a third straight AFLW flag in the grand final", "AAP", True),
    (29, "SYDNEY", "Court keeps Sam Wood jailed after prison-call ruling", "AAP", False),
    (30, "WELLINGTON", "Report details Jacinda Ardern's $20m fund for women and girls", "AAP", False),
    (31, "SYDNEY", "ASX 200 up 0.32% to 8,791.9 in Friday trade", "Bloomberg", False),
    (32, "WORLD", "Dollar index at 103.8, heading for a third straight monthly gain", "Reuters", False),
    (33, "BERLIN", "Bundestag due to finalise Germany's 2027 budget on Friday", "DW / dpa", True),
]

DATE_CHECK = [
    "US tariff hikes on China, the EU and Brazil - THURSDAY (AP)",
    "Two Italian technicians killed in Kuwait strike - THURSDAY (Reuters)",
    "Trump urges Putin to 'pull back' in Europe - THURSDAY (Reuters)",
    "Spain's Hernandez de Cos picked to head ECB - THURSDAY (Reuters)",
    "349 Russian fighters died in Mali, leak shows - TUESDAY (Guardian)",
    "Shenzhou 24: first Pakistani astronaut - WEDNESDAY (Xinhua / AP)",
]

FOOTER = (
    "Sources: Reuters - AP - AAP - Yonhap - Asahi - SMMT - DW/dpa - Fox News - "
    "Firstpost - Adobe - Bloomberg  |  REPORTED wire-confirmed - CLAIM one side's "
    "account - FORECAST / FC scheduled or expected  |  Probe edition - 03:00 UTC sweep"
)

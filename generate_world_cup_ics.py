#!/usr/bin/env python3
"""Generate world_cup_2026_calendar.ics — FIFA World Cup 2026 schedule for Google Calendar import.

All kickoff times are sourced as US Eastern Time (ET) from the official FIFA fixture list
(post Dec-2025 draw) and converted to Pacific Time for the calendar (PT = ET - 3h during
the tournament window, since both US Eastern and Pacific observe daylight saving in
June/July 2026). Events are written with TZID=America/Los_Angeles so Google Calendar
displays them correctly in Pacific Time (PDT) regardless of the viewer's default zone.
"""
import datetime as dt

FLAGS = {
    "Mexico": "\U0001F1F2\U0001F1FD",
    "South Africa": "\U0001F1FF\U0001F1E6",
    "South Korea": "\U0001F1F0\U0001F1F7",
    "Czechia": "\U0001F1E8\U0001F1FF",
    "Canada": "\U0001F1E8\U0001F1E6",
    "Bosnia and Herzegovina": "\U0001F1E7\U0001F1E6",
    "Qatar": "\U0001F1F6\U0001F1E6",
    "Switzerland": "\U0001F1E8\U0001F1ED",
    "Brazil": "\U0001F1E7\U0001F1F7",
    "Morocco": "\U0001F1F2\U0001F1E6",
    "Haiti": "\U0001F1ED\U0001F1F9",
    "Scotland": "\U0001F3F4\U000E0067\U000E0062\U000E0073\U000E0063\U000E0074\U000E007F",
    "United States": "\U0001F1FA\U0001F1F8",
    "Paraguay": "\U0001F1F5\U0001F1FE",
    "Australia": "\U0001F1E6\U0001F1FA",
    "Turkiye": "\U0001F1F9\U0001F1F7",
    "Germany": "\U0001F1E9\U0001F1EA",
    "Curacao": "\U0001F1E8\U0001F1FC",
    "Ivory Coast": "\U0001F1E8\U0001F1EE",
    "Ecuador": "\U0001F1EA\U0001F1E8",
    "Netherlands": "\U0001F1F3\U0001F1F1",
    "Japan": "\U0001F1EF\U0001F1F5",
    "Sweden": "\U0001F1F8\U0001F1EA",
    "Tunisia": "\U0001F1F9\U0001F1F3",
    "Belgium": "\U0001F1E7\U0001F1EA",
    "Egypt": "\U0001F1EA\U0001F1EC",
    "Iran": "\U0001F1EE\U0001F1F7",
    "New Zealand": "\U0001F1F3\U0001F1FF",
    "Spain": "\U0001F1EA\U0001F1F8",
    "Cape Verde": "\U0001F1E8\U0001F1FB",
    "Saudi Arabia": "\U0001F1F8\U0001F1E6",
    "Uruguay": "\U0001F1FA\U0001F1FE",
    "France": "\U0001F1EB\U0001F1F7",
    "Senegal": "\U0001F1F8\U0001F1F3",
    "Iraq": "\U0001F1EE\U0001F1F6",
    "Norway": "\U0001F1F3\U0001F1F4",
    "Argentina": "\U0001F1E6\U0001F1F7",
    "Algeria": "\U0001F1E9\U0001F1FF",
    "Austria": "\U0001F1E6\U0001F1F9",
    "Jordan": "\U0001F1EF\U0001F1F4",
    "Portugal": "\U0001F1F5\U0001F1F9",
    "DR Congo": "\U0001F1E8\U0001F1E9",
    "Uzbekistan": "\U0001F1FA\U0001F1FF",
    "Colombia": "\U0001F1E8\U0001F1F4",
    "England": "\U0001F3F4\U000E0067\U000E0062\U000E0065\U000E006E\U000E0067\U000E007F",
    "Croatia": "\U0001F1ED\U0001F1F7",
    "Ghana": "\U0001F1EC\U0001F1ED",
    "Panama": "\U0001F1F5\U0001F1E6",
}

# Display name overrides (data uses ASCII keys above for FLAGS lookups)
DISPLAY = {"Turkiye": "Türkiye", "Curacao": "Curaçao"}


def name(team):
    return DISPLAY.get(team, team)


def flag(team):
    return FLAGS[team]


STREAMING_INFO = (
    "How to watch in the US (3 options, incl. Spanish-language coverage):\\n"
    "1) FOX / FS1 (English, over-the-air + cable) - also streams via the FOX Sports app "
    "or the FOX One streaming service: https://www.fox.com/soccer/fifa-world-cup\\n"
    "2) Telemundo / Universo (Spanish, free over-the-air + cable) - NBCUniversal's "
    "Spanish-language home of the tournament, also streams via the Telemundo app\\n"
    "3) Peacock (Spanish) - streams every match of the tournament live with Telemundo's "
    "Spanish-language commentary: https://www.peacocktv.com\\n"
    "(Alt.: FOX/FS1 feeds are also available via Fubo, YouTube TV, Hulu + Live TV, Sling TV "
    "and DirecTV Stream.)\\n"
    "Note: kickoff times reflect the official schedule published after the Dec. 2025 draw - "
    "double check FIFA.com closer to matchday in case of changes."
)

# ---------------------------------------------------------------------------
# Match data: (match_no, date "YYYY-MM-DD", ET kickoff "HH:MM" 24h, venue, city,
#              round label, home, away, is_knockout)
# ET is used as the common reference and converted to Pacific (ET - 3h) below.
# ---------------------------------------------------------------------------
MATCHES = [
    # ---------------- GROUP STAGE ----------------
    # Group A
    (1, "2026-06-11", "15:00", "Estadio Azteca", "Mexico City", "Group A", "Mexico", "South Africa", False),
    (2, "2026-06-11", "22:00", "Estadio Akron", "Guadalajara", "Group A", "South Korea", "Czechia", False),
    (9, "2026-06-18", "12:00", "Mercedes-Benz Stadium", "Atlanta", "Group A", "Czechia", "South Africa", False),
    (10, "2026-06-18", "21:00", "Estadio Akron", "Guadalajara", "Group A", "Mexico", "South Korea", False),
    (33, "2026-06-24", "21:00", "Estadio Azteca", "Mexico City", "Group A", "Czechia", "Mexico", False),
    (34, "2026-06-24", "21:00", "Estadio BBVA", "Monterrey", "Group A", "South Africa", "South Korea", False),

    # Group B
    (3, "2026-06-12", "15:00", "BMO Field", "Toronto", "Group B", "Canada", "Bosnia and Herzegovina", False),
    (5, "2026-06-13", "15:00", "Levi's Stadium", "Santa Clara", "Group B", "Qatar", "Switzerland", False),
    (13, "2026-06-18", "15:00", "SoFi Stadium", "Inglewood", "Group B", "Switzerland", "Bosnia and Herzegovina", False),
    (14, "2026-06-18", "18:00", "BC Place", "Vancouver", "Group B", "Canada", "Qatar", False),
    (35, "2026-06-24", "15:00", "BC Place", "Vancouver", "Group B", "Switzerland", "Canada", False),
    (36, "2026-06-24", "15:00", "Lumen Field", "Seattle", "Group B", "Bosnia and Herzegovina", "Qatar", False),

    # Group C
    (6, "2026-06-13", "18:00", "MetLife Stadium", "East Rutherford", "Group C", "Brazil", "Morocco", False),
    (7, "2026-06-13", "21:00", "Gillette Stadium", "Foxborough", "Group C", "Haiti", "Scotland", False),
    (15, "2026-06-19", "18:00", "Gillette Stadium", "Foxborough", "Group C", "Scotland", "Morocco", False),
    (16, "2026-06-19", "20:30", "Lincoln Financial Field", "Philadelphia", "Group C", "Brazil", "Haiti", False),
    (37, "2026-06-24", "18:00", "Hard Rock Stadium", "Miami Gardens", "Group C", "Scotland", "Brazil", False),
    (38, "2026-06-24", "18:00", "Mercedes-Benz Stadium", "Atlanta", "Group C", "Morocco", "Haiti", False),

    # Group D
    (4, "2026-06-12", "21:00", "SoFi Stadium", "Inglewood", "Group D", "United States", "Paraguay", False),
    (8, "2026-06-14", "00:00", "BC Place", "Vancouver", "Group D", "Australia", "Turkiye", False),
    (17, "2026-06-19", "15:00", "Lumen Field", "Seattle", "Group D", "United States", "Australia", False),
    (18, "2026-06-20", "00:00", "Levi's Stadium", "Santa Clara", "Group D", "Turkiye", "Paraguay", False),
    (39, "2026-06-25", "22:00", "SoFi Stadium", "Inglewood", "Group D", "Turkiye", "United States", False),
    (40, "2026-06-25", "22:00", "Levi's Stadium", "Santa Clara", "Group D", "Paraguay", "Australia", False),

    # Group E
    (11, "2026-06-14", "13:00", "NRG Stadium", "Houston", "Group E", "Germany", "Curacao", False),
    (12, "2026-06-14", "19:00", "Lincoln Financial Field", "Philadelphia", "Group E", "Ivory Coast", "Ecuador", False),
    (19, "2026-06-20", "16:00", "BMO Field", "Toronto", "Group E", "Germany", "Ivory Coast", False),
    (20, "2026-06-20", "20:00", "Arrowhead Stadium", "Kansas City", "Group E", "Ecuador", "Curacao", False),
    (41, "2026-06-25", "16:00", "MetLife Stadium", "East Rutherford", "Group E", "Ecuador", "Germany", False),
    (42, "2026-06-25", "16:00", "Lincoln Financial Field", "Philadelphia", "Group E", "Curacao", "Ivory Coast", False),

    # Group F
    (21, "2026-06-14", "16:00", "AT&T Stadium", "Arlington", "Group F", "Netherlands", "Japan", False),
    (22, "2026-06-14", "22:00", "Estadio BBVA", "Monterrey", "Group F", "Sweden", "Tunisia", False),
    (23, "2026-06-20", "13:00", "NRG Stadium", "Houston", "Group F", "Netherlands", "Sweden", False),
    (24, "2026-06-21", "00:00", "Estadio BBVA", "Monterrey", "Group F", "Tunisia", "Japan", False),
    (43, "2026-06-25", "19:00", "AT&T Stadium", "Arlington", "Group F", "Japan", "Sweden", False),
    (44, "2026-06-25", "19:00", "Arrowhead Stadium", "Kansas City", "Group F", "Tunisia", "Netherlands", False),

    # Group G
    (27, "2026-06-15", "18:00", "Lumen Field", "Seattle", "Group G", "Belgium", "Egypt", False),
    (29, "2026-06-16", "00:00", "SoFi Stadium", "Inglewood", "Group G", "Iran", "New Zealand", False),
    (47, "2026-06-21", "15:00", "SoFi Stadium", "Inglewood", "Group G", "Belgium", "Iran", False),
    (48, "2026-06-21", "21:00", "BC Place", "Vancouver", "Group G", "New Zealand", "Egypt", False),
    (57, "2026-06-26", "23:00", "Lumen Field", "Seattle", "Group G", "Egypt", "Iran", False),
    (58, "2026-06-26", "23:00", "BC Place", "Vancouver", "Group G", "New Zealand", "Belgium", False),

    # Group H
    (25, "2026-06-15", "13:00", "Mercedes-Benz Stadium", "Atlanta", "Group H", "Spain", "Cape Verde", False),
    (26, "2026-06-15", "18:00", "Hard Rock Stadium", "Miami Gardens", "Group H", "Saudi Arabia", "Uruguay", False),
    (45, "2026-06-21", "12:00", "Mercedes-Benz Stadium", "Atlanta", "Group H", "Spain", "Saudi Arabia", False),
    (46, "2026-06-21", "18:00", "Hard Rock Stadium", "Miami Gardens", "Group H", "Uruguay", "Cape Verde", False),
    (55, "2026-06-26", "20:00", "NRG Stadium", "Houston", "Group H", "Cape Verde", "Saudi Arabia", False),
    (56, "2026-06-26", "20:00", "Estadio Akron", "Guadalajara", "Group H", "Uruguay", "Spain", False),

    # Group I
    (28, "2026-06-16", "15:00", "MetLife Stadium", "East Rutherford", "Group I", "France", "Senegal", False),
    (30, "2026-06-16", "18:00", "Gillette Stadium", "Foxborough", "Group I", "Iraq", "Norway", False),
    (49, "2026-06-22", "17:00", "Lincoln Financial Field", "Philadelphia", "Group I", "France", "Iraq", False),
    (50, "2026-06-22", "20:00", "MetLife Stadium", "East Rutherford", "Group I", "Norway", "Senegal", False),
    (59, "2026-06-26", "15:00", "Gillette Stadium", "Foxborough", "Group I", "Norway", "France", False),
    (60, "2026-06-26", "15:00", "BMO Field", "Toronto", "Group I", "Senegal", "Iraq", False),

    # Group J
    (31, "2026-06-16", "21:00", "Arrowhead Stadium", "Kansas City", "Group J", "Argentina", "Algeria", False),
    (32, "2026-06-17", "00:00", "Levi's Stadium", "Santa Clara", "Group J", "Austria", "Jordan", False),
    (51, "2026-06-22", "13:00", "AT&T Stadium", "Arlington", "Group J", "Argentina", "Austria", False),
    (52, "2026-06-22", "23:00", "Levi's Stadium", "Santa Clara", "Group J", "Jordan", "Algeria", False),
    (63, "2026-06-27", "22:00", "Arrowhead Stadium", "Kansas City", "Group J", "Algeria", "Austria", False),
    (64, "2026-06-27", "22:00", "AT&T Stadium", "Arlington", "Group J", "Jordan", "Argentina", False),

    # Group K
    (53, "2026-06-17", "13:00", "NRG Stadium", "Houston", "Group K", "Portugal", "DR Congo", False),
    # Match number for Uzbekistan vs Colombia inferred (sequence continues 53,54,...)
    (54, "2026-06-17", "22:00", "Estadio Azteca", "Mexico City", "Group K", "Uzbekistan", "Colombia", False),
    (61, "2026-06-23", "13:00", "NRG Stadium", "Houston", "Group K", "Portugal", "Uzbekistan", False),
    (62, "2026-06-23", "22:00", "Estadio Akron", "Guadalajara", "Group K", "Colombia", "DR Congo", False),
    (65, "2026-06-27", "19:30", "Hard Rock Stadium", "Miami Gardens", "Group K", "Colombia", "Portugal", False),
    (66, "2026-06-27", "19:30", "Mercedes-Benz Stadium", "Atlanta", "Group K", "DR Congo", "Uzbekistan", False),

    # Group L
    (67, "2026-06-17", "16:00", "AT&T Stadium", "Arlington", "Group L", "England", "Croatia", False),
    (68, "2026-06-17", "19:00", "BMO Field", "Toronto", "Group L", "Ghana", "Panama", False),
    (69, "2026-06-23", "16:00", "Gillette Stadium", "Foxborough", "Group L", "England", "Ghana", False),
    (70, "2026-06-23", "19:00", "BMO Field", "Toronto", "Group L", "Panama", "Croatia", False),
    (71, "2026-06-27", "17:00", "MetLife Stadium", "East Rutherford", "Group L", "Panama", "England", False),
    (72, "2026-06-27", "17:00", "Lincoln Financial Field", "Philadelphia", "Group L", "Croatia", "Ghana", False),

    # ---------------- ROUND OF 32 ----------------
    (73, "2026-06-28", "15:00", "SoFi Stadium", "Inglewood", "Round of 32", "Runner-up Group A", "Runner-up Group B", True),
    (74, "2026-06-29", "16:30", "Gillette Stadium", "Foxborough", "Round of 32", "Winner Group E", "3rd Place Group A/B/C/D/F", True),
    (76, "2026-06-29", "13:00", "NRG Stadium", "Houston", "Round of 32", "Winner Group C", "Runner-up Group F", True),
    (75, "2026-06-29", "21:00", "Estadio BBVA", "Monterrey", "Round of 32", "Winner Group F", "Runner-up Group C", True),
    (78, "2026-06-30", "13:00", "AT&T Stadium", "Arlington", "Round of 32", "Runner-up Group E", "Runner-up Group I", True),
    (77, "2026-06-30", "17:00", "MetLife Stadium", "East Rutherford", "Round of 32", "Winner Group I", "3rd Place Group C/D/F/G/H", True),
    (79, "2026-06-30", "21:00", "Estadio Azteca", "Mexico City", "Round of 32", "Winner Group A", "3rd Place Group C/E/F/H/I", True),
    (80, "2026-07-01", "12:00", "Mercedes-Benz Stadium", "Atlanta", "Round of 32", "Winner Group L", "3rd Place Group E/H/I/J/K", True),
    (82, "2026-07-01", "16:00", "Lumen Field", "Seattle", "Round of 32", "Winner Group G", "3rd Place Group A/E/H/I/J", True),
    (81, "2026-07-01", "20:00", "Levi's Stadium", "Santa Clara", "Round of 32", "Winner Group D", "3rd Place Group B/E/F/I/J", True),
    (84, "2026-07-02", "15:00", "SoFi Stadium", "Inglewood", "Round of 32", "Winner Group H", "Runner-up Group J", True),
    (83, "2026-07-02", "19:00", "BMO Field", "Toronto", "Round of 32", "Runner-up Group K", "Runner-up Group L", True),
    (85, "2026-07-02", "23:00", "BC Place", "Vancouver", "Round of 32", "Winner Group B", "3rd Place Group E/F/G/I/J", True),
    (88, "2026-07-03", "14:00", "AT&T Stadium", "Arlington", "Round of 32", "Runner-up Group D", "Runner-up Group G", True),
    (86, "2026-07-03", "18:00", "Hard Rock Stadium", "Miami Gardens", "Round of 32", "Winner Group J", "Runner-up Group H", True),
    (87, "2026-07-03", "21:30", "Arrowhead Stadium", "Kansas City", "Round of 32", "Winner Group K", "3rd Place Group D/E/I/J/L", True),

    # ---------------- ROUND OF 16 ----------------
    (90, "2026-07-04", "13:00", "NRG Stadium", "Houston", "Round of 16", "Winner Match 73", "Winner Match 75", True),
    (89, "2026-07-04", "17:00", "Lincoln Financial Field", "Philadelphia", "Round of 16", "Winner Match 74", "Winner Match 77", True),
    (91, "2026-07-05", "16:00", "MetLife Stadium", "East Rutherford", "Round of 16", "Winner Match 76", "Winner Match 78", True),
    (92, "2026-07-05", "20:00", "Estadio Azteca", "Mexico City", "Round of 16", "Winner Match 79", "Winner Match 80", True),
    (93, "2026-07-06", "15:00", "AT&T Stadium", "Arlington", "Round of 16", "Winner Match 83", "Winner Match 84", True),
    (94, "2026-07-06", "20:00", "Lumen Field", "Seattle", "Round of 16", "Winner Match 81", "Winner Match 82", True),
    (95, "2026-07-07", "12:00", "Mercedes-Benz Stadium", "Atlanta", "Round of 16", "Winner Match 86", "Winner Match 88", True),
    (96, "2026-07-07", "16:00", "BC Place", "Vancouver", "Round of 16", "Winner Match 85", "Winner Match 87", True),

    # ---------------- QUARTERFINALS ----------------
    (97, "2026-07-09", "16:00", "Gillette Stadium", "Foxborough", "Quarterfinals", "Winner Match 89", "Winner Match 90", True),
    (98, "2026-07-10", "15:00", "SoFi Stadium", "Inglewood", "Quarterfinals", "Winner Match 93", "Winner Match 94", True),
    (99, "2026-07-11", "17:00", "Hard Rock Stadium", "Miami Gardens", "Quarterfinals", "Winner Match 91", "Winner Match 92", True),
    (100, "2026-07-11", "21:00", "Arrowhead Stadium", "Kansas City", "Quarterfinals", "Winner Match 95", "Winner Match 96", True),

    # ---------------- SEMIFINALS ----------------
    (101, "2026-07-14", "15:00", "AT&T Stadium", "Arlington", "Semifinals", "Winner Match 97", "Winner Match 98", True),
    (102, "2026-07-15", "15:00", "Mercedes-Benz Stadium", "Atlanta", "Semifinals", "Winner Match 99", "Winner Match 100", True),

    # ---------------- THIRD PLACE & FINAL ----------------
    (103, "2026-07-18", "17:00", "Hard Rock Stadium", "Miami Gardens", "Third Place Match", "Loser Match 101", "Loser Match 102", True),
    (104, "2026-07-19", "15:00", "MetLife Stadium", "East Rutherford", "Final", "Winner Match 101", "Winner Match 102", True),
]


def et_to_pacific(date_str, et_time_str):
    """Convert an ET HH:MM on the given date to Pacific local time (ET-3h), with date rollover."""
    base = dt.datetime.strptime(f"{date_str} {et_time_str}", "%Y-%m-%d %H:%M")
    pacific = base - dt.timedelta(hours=3)
    return pacific


def fold(line):
    """RFC5545 line folding at 75 octets."""
    out = []
    while len(line.encode("utf-8")) > 75:
        # find a safe byte cut point <=75 that doesn't split a multi-byte char
        cut = 75
        b = line.encode("utf-8")
        while True:
            try:
                b[:cut].decode("utf-8")
                break
            except UnicodeDecodeError:
                cut -= 1
        out.append(line[: len(b[:cut].decode("utf-8"))])
        line = " " + line[len(b[:cut].decode("utf-8")):]
    out.append(line)
    return "\r\n".join(out)


def build_event(m):
    num, date_s, et_time, venue, city, round_label, home, away, knockout = m
    start = et_to_pacific(date_s, et_time)
    end = start + dt.timedelta(hours=2)

    if knockout:
        title = f"{home} vs {away} - {round_label}"
    else:
        title = f"{name(home)} {flag(home)} vs {name(away)} {flag(away)} - {round_label}"

    desc_lines = [
        f"Match {num} of 104 - FIFA World Cup 2026 ({round_label})",
        f"Venue: {venue}, {city}",
        "",
        STREAMING_INFO,
    ]
    description = "\\n".join(desc_lines)
    summary = title.replace(",", "\\,").replace(";", "\\;")
    location = f"{venue}, {city}".replace(",", "\\,")
    uid = f"wc2026-match-{num}@blateroid"

    lines = [
        "BEGIN:VEVENT",
        f"UID:{uid}",
        f"DTSTAMP:{dt.datetime.utcnow().strftime('%Y%m%dT%H%M%SZ')}",
        f"DTSTART;TZID=America/Los_Angeles:{start.strftime('%Y%m%dT%H%M%S')}",
        f"DTEND;TZID=America/Los_Angeles:{end.strftime('%Y%m%dT%H%M%S')}",
        f"SUMMARY:{summary}",
        f"DESCRIPTION:{description}",
        f"LOCATION:{location}",
        "END:VEVENT",
    ]
    return "\r\n".join(fold(l) for l in lines)


def main():
    header = """BEGIN:VCALENDAR
VERSION:2.0
PRODID:-//Blateroid//World Cup 2026 Schedule//EN
CALSCALE:GREGORIAN
METHOD:PUBLISH
X-WR-CALNAME:FIFA World Cup 2026
X-WR-TIMEZONE:America/Los_Angeles
BEGIN:VTIMEZONE
TZID:America/Los_Angeles
X-LIC-LOCATION:America/Los_Angeles
BEGIN:DAYLIGHT
TZOFFSETFROM:-0800
TZOFFSETTO:-0700
TZNAME:PDT
DTSTART:19700308T020000
RRULE:FREQ=YEARLY;BYMONTH=3;BYDAY=2SU
END:DAYLIGHT
BEGIN:STANDARD
TZOFFSETFROM:-0700
TZOFFSETTO:-0800
TZNAME:PST
DTSTART:19701101T020000
RRULE:FREQ=YEARLY;BYMONTH=11;BYDAY=1SU
END:STANDARD
END:VTIMEZONE"""

    sorted_matches = sorted(MATCHES, key=lambda m: (m[1], m[2]))
    events = "\r\n".join(build_event(m) for m in sorted_matches)
    body = f"{header}\r\n{events}\r\nEND:VCALENDAR\r\n"

    with open("world_cup_2026_calendar.ics", "w", encoding="utf-8", newline="") as f:
        f.write(body)

    print(f"Wrote {len(MATCHES)} matches to world_cup_2026_calendar.ics")


if __name__ == "__main__":
    main()

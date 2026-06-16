#!/usr/bin/env python3
"""Generate seattle_drone_shows_2026.ics — FIFA World Cup 2026 Seattle drone scoreboard shows.

Visit Seattle hosts free drone scoreboard shows above the Space Needle at Seattle Center
after each of the 6 FIFA World Cup 2026 matches played at Lumen Field in Seattle.
Hundreds of drones form the final score and both teams' flags in the sky.
Duration: ~12 minutes. Viewing: Fisher Pavilion or International Fountain, Seattle Center.
All times are in Pacific Time (PDT, UTC-7 in June/July 2026).
"""
import datetime as dt

DESCRIPTION = (
    "🚁 FREE drone scoreboard show above the Space Needle at Seattle Center — "
    "hundreds of drones will light up the sky displaying the final score and both "
    "teams' flags from tonight's World Cup match at Lumen Field.\\n\\n"
    "Duration: ~12 minutes\\n"
    "Best viewing: Fisher Pavilion or International Fountain at Seattle Center\\n"
    "Address: 305 Harrison St, Seattle, WA 98109\\n"
    "Admission: FREE & open to the public\\n\\n"
    "Organized by Visit Seattle | visitseattle.org/sea26/drone-shows/"
)

# Shows: (date, start_time_pt 24h, end_time_pt 24h, match_description, time_confirmed)
# All times are Pacific local (PDT = UTC-7 in June/July 2026)
SHOWS = [
    (
        "2026-06-15",
        "22:00", "22:15",
        "Belgium 🇧🇪 vs Egypt 🇪🇬 — Scoreboard Drone Show (Group G)",
        "Following Match 27: Belgium vs Egypt at Lumen Field (kickoff 12:00 PM PT). "
        "Drones display the final score and team flags above the Space Needle.",
        True,
    ),
    (
        "2026-06-19",
        "22:00", "22:15",
        "United States 🇺🇸 vs Australia 🇦🇺 — Scoreboard Drone Show (Group D)",
        "Following Match 17: USA vs Australia at Lumen Field (kickoff 12:00 PM PT). "
        "Drones display the final score and team flags above the Space Needle. "
        "Note: exact show time not yet officially confirmed — check visitseattle.org/sea26/drone-shows/ for updates.",
        False,
    ),
    (
        "2026-06-24",
        "22:00", "22:15",
        "Bosnia and Herzegovina 🇧🇦 vs Qatar 🇶🇦 — Scoreboard Drone Show (Group B)",
        "Following Match 36: Bosnia and Herzegovina vs Qatar at Lumen Field (kickoff 12:00 PM PT). "
        "Drones display the final score and team flags above the Space Needle.",
        True,
    ),
    (
        "2026-06-26",
        "23:00", "23:15",
        "Egypt 🇪🇬 vs Iran 🇮🇷 — Scoreboard Drone Show (Group G)",
        "Following Match 57: Egypt vs Iran at Lumen Field (kickoff 8:00 PM PT). "
        "Drones display the final score and team flags above the Space Needle. "
        "Show scheduled after 11 PM PT to allow match + extra time to conclude.",
        True,
    ),
    (
        "2026-07-01",
        "23:30", "23:45",
        "Round of 32 (Match 82) — Scoreboard Drone Show",
        "Following Match 82: Winner Group G vs Best 3rd Place (Group A/E/H/I/J) at Lumen Field "
        "(kickoff 1:00 PM PT). "
        "Drones display the final score and team flags above the Space Needle.",
        True,
    ),
    (
        "2026-07-06",
        "22:00", "22:15",
        "Round of 16 (Match 94) — Scoreboard Drone Show",
        "Following Match 94: Winner Match 81 vs Winner Match 82 at Lumen Field "
        "(kickoff 5:00 PM PT). "
        "Drones display the final score and team flags above the Space Needle. "
        "Note: exact show time not yet officially confirmed — check visitseattle.org/sea26/drone-shows/ for updates.",
        False,
    ),
]


def fold(line):
    out = []
    while len(line.encode("utf-8")) > 75:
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


def make_event(idx, show):
    date_s, start_t, end_t, title, match_note, confirmed = show
    start = dt.datetime.strptime(f"{date_s} {start_t}", "%Y-%m-%d %H:%M")
    end = dt.datetime.strptime(f"{date_s} {end_t}", "%Y-%m-%d %H:%M")
    if end < start:
        end += dt.timedelta(days=1)

    time_note = "" if confirmed else " (time approx — confirm at visitseattle.org/sea26/drone-shows/)"
    full_title = f"{title}{time_note}"

    desc = f"{match_note}\\n\\n{DESCRIPTION}"

    uid = f"wc2026-seattle-drone-show-{idx}@blateroid"

    lines = [
        "BEGIN:VEVENT",
        f"UID:{uid}",
        f"DTSTAMP:{dt.datetime.utcnow().strftime('%Y%m%dT%H%M%SZ')}",
        f"DTSTART;TZID=America/Los_Angeles:{start.strftime('%Y%m%dT%H%M%S')}",
        f"DTEND;TZID=America/Los_Angeles:{end.strftime('%Y%m%dT%H%M%S')}",
        f"SUMMARY:{full_title.replace(',', chr(92)+',')}",
        f"DESCRIPTION:{desc}",
        "LOCATION:Space Needle / Seattle Center\\, 305 Harrison St\\, Seattle\\, WA 98109",
        "END:VEVENT",
    ]
    return "\r\n".join(fold(l) for l in lines)


def main():
    header = """BEGIN:VCALENDAR
VERSION:2.0
PRODID:-//Blateroid//Seattle World Cup Drone Shows 2026//EN
CALSCALE:GREGORIAN
METHOD:PUBLISH
X-WR-CALNAME:Seattle World Cup 2026 — Drone Scoreboard Shows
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

    events = "\r\n".join(make_event(i + 1, s) for i, s in enumerate(SHOWS))
    body = f"{header}\r\n{events}\r\nEND:VCALENDAR\r\n"

    with open("seattle_drone_shows_2026.ics", "w", encoding="utf-8", newline="") as f:
        f.write(body)

    print(f"Wrote {len(SHOWS)} drone show events to seattle_drone_shows_2026.ics")
    for i, s in enumerate(SHOWS):
        date_s, start_t, _, title, _, confirmed = s
        conf = "✅" if confirmed else "⚠️ time approx"
        print(f"  {date_s} {start_t} PT — {title[:60]} {conf}")


if __name__ == "__main__":
    main()

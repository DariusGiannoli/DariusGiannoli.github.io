"""Merge Cloudflare visit countries into the static homepage footer."""

import json
import os
import re
from datetime import datetime, timedelta, timezone
from html import escape
from pathlib import Path
from urllib.request import Request, urlopen

HOME = Path("index.html")
COUNTRIES = Path(__file__).with_name("countries.json")
DAY = timedelta(days=1)
FIGURE = re.compile(r'            <figure class="visitor-map" data-countries="([A-Z,]+)">.*?</figure>', re.S)
QUERY = """
query VisitorCountries($start: Time!, $end: Time!) {
  viewer {
    accounts(filter: {accountTag: "6978fdc45cce58fd9cbb0454583cac76"}) {
      rumPageloadEventsAdaptiveGroups(limit: 300, filter: {
        siteTag: "ad9d83b1a8874caf8ece75682fe0ee9d",
        requestHost: "dariusgiannoli.com", bot: 0,
        datetime_geq: $start, datetime_lt: $end
      }) {
        dimensions { countryName }
        sum { visits }
      }
    }
  }
}
"""


def visit_countries(start, end):
    variables = {"start": start.strftime("%Y-%m-%dT%H:%M:%SZ"), "end": end.strftime("%Y-%m-%dT%H:%M:%SZ")}
    request = Request(
        "https://api.cloudflare.com/client/v4/graphql",
        data=json.dumps({"query": QUERY, "variables": variables}).encode(),
        headers={"Authorization": "Bearer " + os.environ["CLOUDFLARE_ANALYTICS_TOKEN"], "Content-Type": "application/json"},
    )
    with urlopen(request, timeout=35) as response:
        result = json.load(response)
    if result.get("errors"):
        raise RuntimeError([error["message"] for error in result["errors"]])
    account, = result["data"]["viewer"]["accounts"]
    rows = account["rumPageloadEventsAdaptiveGroups"]
    return {row["dimensions"]["countryName"] for row in rows if row["sum"]["visits"] > 0}


def render(codes, locations, today):
    names = sorted(escape(locations[code][0]) for code in codes)
    markers = []
    for code in sorted(codes):
        name, x, y = locations[code]
        # The basemap ends north of Antarctica. Its name still belongs in the list.
        if 0 <= y <= 155:
            markers.append(f'                    <circle cx="{x}" cy="{y}" r="3.6"><title>{escape(name)}</title></circle>')
    country_list = f'<p class="visitor-countries">{", ".join(names)}</p>'
    if len(names) > 5:
        country_list = f'<details><summary>{len(names)} countries and territories</summary>{country_list}</details>'
    return f'''            <figure class="visitor-map" data-countries="{",".join(sorted(codes))}">
                <svg viewBox="0 0 320 155" width="320" height="155" aria-hidden="true" focusable="false">
                    <image href="/assets/world-land.svg" width="320" height="155" />
{chr(10).join(markers)}
                </svg>
                <figcaption>
                    <h2>Where people visit from</h2>
                    {country_list}
                    <small>Updated <time datetime="{today.isoformat()}">{today.day} {today:%B %Y}</time></small>
                </figcaption>
            </figure>'''


def main():
    source = HOME.read_text()
    figure, = FIGURE.finditer(source)
    locations = json.loads(COUNTRIES.read_text())
    observed = set(figure[1].split(","))
    last_date = re.search(r'<time datetime="([0-9-]+)">', figure[0])[1]
    now = datetime.now(timezone.utc)
    # Overlap the previous refresh to catch delayed reporting. Use one-day API windows.
    start = max(datetime.fromisoformat(last_date).replace(tzinfo=timezone.utc) - DAY, now - 29 * DAY)
    found = set()
    while start < now:
        end = min(start + DAY, now)
        found.update(visit_countries(start, end))
        start = end
    countries = observed | (found & locations.keys())
    updated = render(countries, locations, now.date())
    HOME.write_text(source[:figure.start()] + updated + source[figure.end():])
    print(f"Cloudflare returned {len(found & locations.keys())} visit countries. Map contains {len(countries)}.")


if __name__ == "__main__":
    main()

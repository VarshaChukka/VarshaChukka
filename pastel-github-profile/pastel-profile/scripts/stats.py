#!/usr/bin/env python3
"""Draws pastel stats.svg and activity.svg from the GitHub GraphQL API.
Used by .github/workflows/pastel-stats.yml. Standard library only."""
import datetime as dt, html, json, os, pathlib, sys, urllib.request

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / "customize"))
from lettering import text as letters

OUT = pathlib.Path(__file__).resolve().parent.parent / "assets"
INK, SOFT, IVORY, BEIGE = "#4A3F4B", "#7A6B76", "#FBF7F0", "#E8DCCB"
PASTELS = ["#D9A9AC", "#B7C4AA", "#C9BFD9", "#A9C5D3", "#DCC6A8", "#E7D3D0"]

def gql(query, variables):
    req = urllib.request.Request("https://api.github.com/graphql",
        data=json.dumps({"query": query, "variables": variables}).encode(),
        headers={"Authorization": "bearer " + os.environ["GITHUB_TOKEN"], "User-Agent": "pastel-stats"})
    with urllib.request.urlopen(req, timeout=60) as r:
        res = json.load(r)
    if res.get("errors"):
        raise SystemExit(res["errors"])
    return res["data"]

def fetch(login):
    u = gql("query($l:String!){user(login:$l){createdAt followers{totalCount}}}", {"l": login})["user"]
    now = dt.datetime.now(dt.timezone.utc)
    days = {}
    for year in range(int(u["createdAt"][:4]), now.year + 1):
        end = min(now, dt.datetime(year, 12, 31, 23, 59, 59, tzinfo=dt.timezone.utc))
        c = gql("query($l:String!,$f:DateTime!,$t:DateTime!){user(login:$l){contributionsCollection(from:$f,to:$t){contributionCalendar{weeks{contributionDays{date contributionCount}}}}}}",
                {"l": login, "f": f"{year}-01-01T00:00:00Z", "t": end.strftime("%Y-%m-%dT%H:%M:%SZ")})
        for w in c["user"]["contributionsCollection"]["contributionCalendar"]["weeks"]:
            for d in w["contributionDays"]:
                days[d["date"]] = d["contributionCount"]
    repos, cursor = [], None
    while True:
        r = gql("query($l:String!,$c:String){user(login:$l){repositories(first:100,after:$c,ownerAffiliations:OWNER,isFork:false,privacy:PUBLIC){totalCount pageInfo{hasNextPage endCursor} nodes{stargazerCount languages(first:20){edges{size node{name}}}}}}}",
                {"l": login, "c": cursor})["user"]["repositories"]
        repos += r["nodes"]
        if not r["pageInfo"]["hasNextPage"]:
            break
        cursor = r["pageInfo"]["endCursor"]
    langs = {}
    for repo in repos:
        for e in repo["languages"]["edges"]:
            if e["node"]["name"] != "Jupyter Notebook":  # notebook output would swamp the chart
                langs[e["node"]["name"]] = langs.get(e["node"]["name"], 0) + e["size"]
    return days, langs, r["totalCount"], sum(x["stargazerCount"] for x in repos)

def streaks(days, today):
    longest = run = 0
    for d in sorted(k for k in days if k <= today):
        run = run + 1 if days[d] else 0
        longest = max(longest, run)
    cur, d = 0, dt.date.fromisoformat(today)
    if not days.get(today):          # today isn't over yet
        d -= dt.timedelta(1)
    while days.get(d.isoformat()):
        cur += 1
        d -= dt.timedelta(1)
    return cur, longest

def t(x, y, s, size, fill=INK, anchor="middle", serif=False):
    return letters(x, y, s, size, "s" if serif else "n", fill, anchor)

def save(name, h, body, label):
    (OUT / name).write_text(f'<svg xmlns="http://www.w3.org/2000/svg" width="880" height="{h}" viewBox="0 0 880 {h}" role="img" aria-label="{html.escape(label)}"><title>{html.escape(label)}</title><rect x="1" y="1" width="878" height="{h-2}" rx="22" fill="{IVORY}" stroke="{BEIGE}"/>{body}</svg>', encoding="utf-8")

def draw(days, langs, nrepos, stars, today):
    cur, longest = streaks(days, today)
    total = sum(v for k, v in days.items() if k <= today)
    body = ""
    for i, (val, lab) in enumerate([(total, "total contributions"), (cur, "current streak, days"), (longest, "longest streak, days"), (nrepos, "public repositories"), (stars, "stars earned")]):
        x = 96 + i * 172
        body += f'<circle cx="{x}" cy="72" r="46" fill="{PASTELS[i]}" opacity=".35"/>' + t(x, 85, f"{val:,}", 36, serif=True) + t(x, 144, lab, 15, SOFT)
    top = sorted(langs.items(), key=lambda kv: -kv[1])[:6]
    whole = sum(v for _, v in top)
    body += f'<path d="M40 172h800" stroke="{BEIGE}"/>' + t(40, 210, "Most used languages", 26, anchor="start", serif=True)
    if whole:
        x = 40.0
        body += '<clipPath id="b"><rect x="40" y="228" width="800" height="16" rx="8"/></clipPath><g clip-path="url(#b)">'
        for i, (_, v) in enumerate(top):
            w = 800 * v / whole
            body += f'<rect x="{x:.2f}" y="228" width="{w:.2f}" height="16" fill="{PASTELS[i]}"/>'
            x += w
        body += "</g>"
        for i, (n, v) in enumerate(top):
            x, y = 48 + (i % 3) * 270, 276 + (i // 3) * 30
            body += f'<circle cx="{x}" cy="{y-5}" r="6" fill="{PASTELS[i]}"/>' + t(x + 14, y, f"{n}  {100*v/whole:.1f}%", 15, anchor="start")
    else:
        body += t(40, 250, "No public language data yet.", 15, SOFT, "start")
    save("stats.svg", 330, body + t(840, 210, f"updated {today}", 13, SOFT, "end"),
         f"{total} total contributions, current streak {cur} days, longest streak {longest} days. Top languages: " + ", ".join(n for n, _ in top))

    last = [(dt.date.fromisoformat(today) - dt.timedelta(30 - i)) for i in range(31)]
    vals = [days.get(d.isoformat(), 0) for d in last]
    peak = max(max(vals), 4)
    pts = [(55 + i * 770 / 30, 210 - v / peak * 130) for i, v in enumerate(vals)]
    line = f"M{pts[0][0]:.1f} {pts[0][1]:.1f}" + "".join(f"C{(a[0]+b[0])/2:.1f} {a[1]:.1f} {(a[0]+b[0])/2:.1f} {b[1]:.1f} {b[0]:.1f} {b[1]:.1f}" for a, b in zip(pts, pts[1:]))
    body = '<style>.l{stroke-dasharray:3000;animation:d 3s ease-out}@keyframes d{from{stroke-dashoffset:3000}}</style>'
    body += t(40, 48, "The last 31 days", 26, anchor="start", serif=True) + t(840, 48, f"{sum(vals)} contributions", 15, SOFT, "end")
    for g in (80, 145, 210):
        body += f'<path d="M55 {g}h770" stroke="{BEIGE}" stroke-dasharray="3 6"/>'
    body += t(42, 85, peak, 12, SOFT, "end") + t(42, 215, 0, 12, SOFT, "end")
    body += f'<path d="{line}L825 210L55 210Z" fill="#EBC8C6" opacity=".35"/><path class="l" d="{line}" fill="none" stroke="#B87C85" stroke-width="2.5"/>'
    body += "".join(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="3" fill="#8E7BA8"/>' for (x, y), v in zip(pts, vals) if v)
    for i in range(0, 31, 5):
        body += t(f"{pts[i][0]:.1f}", 238, last[i].strftime("%d %b"), 12, SOFT)
    save("activity.svg", 260, body, f"{sum(vals)} contributions in the last 31 days")

if __name__ == "__main__":
    login = os.environ["GITHUB_LOGIN"]
    draw(*fetch(login), dt.datetime.now(dt.timezone.utc).date().isoformat())

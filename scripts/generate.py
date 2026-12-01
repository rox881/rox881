import json
import os
import urllib.request

USERNAME = os.getenv("GITHUB_USERNAME", "rox881")
TOKEN = os.getenv("GITHUB_TOKEN", "")
OUT_DIR = "assets"
os.makedirs(OUT_DIR, exist_ok=True)


def fetch_github_data():
    if not TOKEN:
        return {
            "stars": 40, "commits": 191, "prs": 5, "followers": 50, "repos": 22,
            "total_contribs": 191,
            "langs": [("Python", 68, "#00f5d4"), ("JavaScript", 14, "#ffb703"), ("HTML", 10, "#ff2e93"), ("CSS", 8, "#fb5607")],
            "weeks": [[(w + d) % 5 for d in range(7)] for w in range(52)],
        }

    query = """
    query($login: String!) {
      user(login: $login) {
        followers { totalCount }
        repositories(first: 100, ownerAffiliations: OWNER, isFork: false) {
          totalCount
          nodes {
            stargazerCount
            languages(first: 5, orderBy: {field: SIZE, direction: DESC}) {
              edges { size node { name color } }
            }
          }
        }
        contributionsCollection {
          totalCommitContributions
          totalPullRequestContributions
          contributionCalendar {
            totalContributions
            weeks { contributionDays { contributionCount } }
          }
        }
      }
    }
    """
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        data=json.dumps({"query": query, "variables": {"login": USERNAME}}).encode(),
        headers={"Authorization": f"Bearer {TOKEN}", "Content-Type": "application/json"},
    )
    with urllib.request.urlopen(req) as resp:
        u = json.loads(resp.read().decode())["data"]["user"]

    repos = u["repositories"]["nodes"]
    stars = sum(r["stargazerCount"] for r in repos)
    lang_bytes = {}
    for r in repos:
        for e in r["languages"]["edges"]:
            n = e["node"]["name"]
            lang_bytes[n] = lang_bytes.get(n, 0) + e["size"]

    total_b = sum(lang_bytes.values()) or 1
    palette = ["#00f5d4", "#ff2e93", "#ffb703", "#fb5607", "#9b5de5"]
    top_langs = sorted(lang_bytes.items(), key=lambda x: x[1], reverse=True)[:5]
    langs = [(n, max(1, round(b * 100 / total_b)), palette[i % len(palette)]) for i, (n, b) in enumerate(top_langs)]

    cal = u["contributionsCollection"]["contributionCalendar"]
    weeks = [[d["contributionCount"] for d in w["contributionDays"]] for w in cal["weeks"]]

    return {
        "stars": stars,
        "commits": u["contributionsCollection"]["totalCommitContributions"],
        "prs": u["contributionsCollection"]["totalPullRequestContributions"],
        "followers": u["followers"]["totalCount"],
        "repos": u["repositories"]["totalCount"],
        "total_contribs": cal["totalContributions"],
        "langs": langs,
        "weeks": weeks,
    }


def make_hero():
    rain = "\n".join(
        f'<line x1="{x}" y1="-20" x2="{x - 10}" y2="10" stroke="#00f5d4" stroke-width="1.2" opacity="0.35">'
        f'<animateTransform attributeName="transform" type="translate" from="0 0" to="-40 280" dur="{1.2 + (i % 5) * 0.25:.2f}s" repeatCount="indefinite"/></line>'
        for i, x in enumerate(range(30, 920, 38))
    )
    buildings = [
        (0, 145, 70), (65, 115, 60), (120, 150, 55), (170, 95, 75), (240, 135, 65),
        (595, 125, 65), (655, 90, 75), (725, 140, 60), (780, 110, 65), (840, 150, 65),
    ]
    skyline = "\n".join(
        f'<rect x="{x}" y="{y}" width="{w}" height="{260 - y}" fill="#140826" stroke="#2d1254" stroke-width="1"/>'
        for x, y, w in buildings
    )
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 260" width="900" height="260">
  <defs>
    <linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#0b0318"/><stop offset="60%" stop-color="#240b4c"/><stop offset="100%" stop-color="#ff2e93"/>
    </linearGradient>
    <linearGradient id="sun" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#ffb703"/><stop offset="100%" stop-color="#ff2e93"/>
    </linearGradient>
    <filter id="glow"><feGaussianBlur stdDeviation="3.5" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
  </defs>
  <rect width="900" height="260" fill="url(#sky)"/>
  <circle cx="450" cy="185" r="78" fill="url(#sun)"/>
  <rect x="360" y="170" width="180" height="5" fill="#240b4c"/>
  <rect x="360" y="185" width="180" height="7" fill="#240b4c"/>
  <rect x="360" y="203" width="180" height="9" fill="#240b4c"/>
  {skyline}
  <rect y="220" width="900" height="40" fill="#0d0618"/>
  <line x1="0" y1="220" x2="900" y2="220" stroke="#00f5d4" stroke-width="2" filter="url(#glow)"/>
  {rain}
  <!-- GTA Wanted Stars HUD -->
  <text x="875" y="34" text-anchor="end" fill="#ffb703" font-family="Courier New, monospace" font-size="18" font-weight="bold" filter="url(#glow)">★ ★ ★ ★ ★</text>
  <text x="875" y="52" text-anchor="end" fill="#00f5d4" font-family="Courier New, monospace" font-size="11">MUMBAI // AI OPS</text>
  <!-- Title -->
  <text x="450" y="102" text-anchor="middle" fill="#ff2e93" font-family="Impact, Arial Black, sans-serif" font-size="62" letter-spacing="6" filter="url(#glow)">GAURAV</text>
  <rect x="225" y="120" width="450" height="28" rx="4" fill="#0b0318" fill-opacity="0.85" stroke="#00f5d4" stroke-width="1.5"/>
  <text x="450" y="139" text-anchor="middle" fill="#00f5d4" font-family="Courier New, monospace" font-size="14" font-weight="bold">AI/ML ENGINEER  //  AGENTIC AI  //  LLMs</text>
  <!-- Animated Headlight Streak -->
  <rect x="-120" y="236" width="90" height="4" rx="2" fill="#ffb703" filter="url(#glow)">
    <animate attributeName="x" from="-120" to="950" dur="2.6s" repeatCount="indefinite"/>
  </rect>
</svg>'''
    open(f"{OUT_DIR}/hero.svg", "w", encoding="utf-8").write(svg)


def make_stats(d):
    bars = ""
    for i, (name, pct, color) in enumerate(d["langs"]):
        y = 72 + i * 26
        w = max(8, int(pct * 2.4))
        bars += f'''
  <text x="470" y="{y}" fill="#ffffff" font-family="Courier New, monospace" font-size="13">{name.upper()}</text>
  <text x="745" y="{y}" text-anchor="end" fill="{color}" font-family="Courier New, monospace" font-size="13">{pct}%</text>
  <rect x="470" y="{y + 5}" width="275" height="6" rx="2" fill="#1e1038"/>
  <rect x="470" y="{y + 5}" width="{w}" height="6" rx="2" fill="{color}"/>'''

    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 225" width="900" height="225">
  <rect width="900" height="225" fill="#0d0618"/>
  <rect x="110" y="16" width="680" height="192" rx="6" fill="#140826" stroke="#ff2e93" stroke-width="2"/>
  <rect x="115" y="21" width="670" height="182" rx="4" fill="none" stroke="#00f5d4" stroke-width="1"/>
  <text x="450" y="45" text-anchor="middle" fill="#ffb703" font-family="Courier New, monospace" font-size="16" font-weight="bold">GTA HUD // GITHUB.COM/{USERNAME.upper()}</text>
  <line x1="140" y1="54" x2="760" y2="54" stroke="#2d1254" stroke-width="1"/>
  <g font-family="Courier New, monospace" font-size="14">
    <text x="150" y="82" fill="#00f5d4">STARS</text><text x="380" y="82" text-anchor="end" fill="#fff">{d["stars"]}</text>
    <text x="150" y="108" fill="#00f5d4">COMMITS (YR)</text><text x="380" y="108" text-anchor="end" fill="#fff">{d["commits"]}</text>
    <text x="150" y="134" fill="#00f5d4">PULL REQUESTS</text><text x="380" y="134" text-anchor="end" fill="#fff">{d["prs"]}</text>
    <text x="150" y="160" fill="#00f5d4">FOLLOWERS</text><text x="380" y="160" text-anchor="end" fill="#fff">{d["followers"]}</text>
    <text x="150" y="186" fill="#00f5d4">PUBLIC REPOS</text><text x="380" y="186" text-anchor="end" fill="#fff">{d["repos"]}</text>
  </g>
  <line x1="425" y1="64" x2="425" y2="192" stroke="#2d1254" stroke-width="1"/>
  {bars}
</svg>'''
    open(f"{OUT_DIR}/stats.svg", "w", encoding="utf-8").write(svg)


def make_project_cards():
    cards = [
        ("card_bdr", "MISSION 01", "AI BDR AGENT", "LangGraph · Groq", "#ff2e93"),
        ("card_kainote", "MISSION 02", "KAINOTE", "Multi-Agent · RAG", "#00f5d4"),
        ("card_report", "MISSION 03", "REPORT GEN", "FastAPI · docxtpl", "#ffb703"),
        ("card_med", "MISSION 04", "MED TRANSCRIBE", "DeepGram · FastAPI", "#fb5607"),
    ]
    for fname, tag, title, stack, accent in cards:
        svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 210 210" width="210" height="210">
  <rect width="210" height="210" rx="8" fill="#140826" stroke="{accent}" stroke-width="2"/>
  <rect x="12" y="12" width="186" height="24" rx="3" fill="#0d0618"/>
  <text x="105" y="29" text-anchor="middle" fill="{accent}" font-family="Courier New, monospace" font-size="12" font-weight="bold">{tag}</text>
  <!-- Retro Pixel Building Silhouette -->
  <rect x="65" y="54" width="80" height="84" fill="#1e1038" stroke="#00f5d4" stroke-width="1.5"/>
  <rect x="78" y="68" width="14" height="14" fill="{accent}" opacity="0.85"/>
  <rect x="118" y="68" width="14" height="14" fill="{accent}" opacity="0.85"/>
  <rect x="78" y="92" width="14" height="14" fill="#00f5d4" opacity="0.7"/>
  <rect x="118" y="92" width="14" height="14" fill="#00f5d4" opacity="0.7"/>
  <rect x="96" y="116" width="18" height="22" fill="#0d0618"/>
  <text x="105" y="168" text-anchor="middle" fill="#ffffff" font-family="Courier New, monospace" font-size="15" font-weight="bold">{title}</text>
  <text x="105" y="188" text-anchor="middle" fill="#00f5d4" font-family="Courier New, monospace" font-size="11">{stack}</text>
</svg>'''
        open(f"{OUT_DIR}/{fname}.svg", "w", encoding="utf-8").write(svg)


def make_contrib(d):
    cells = ""
    for wi, week in enumerate(d["weeks"][-52:]):
        for di, count in enumerate(week):
            color = "#1b0e30" if count == 0 else "#5a189a" if count < 3 else "#ff2e93" if count < 6 else "#ffb703"
            cells += f'<rect x="{48 + wi * 15.5:.1f}" y="{46 + di * 13}" width="11" height="10" rx="2" fill="{color}"/>'

    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 205" width="900" height="205">
  <rect width="900" height="205" fill="#0d0618"/>
  <text x="48" y="30" fill="#ff2e93" font-family="Courier New, monospace" font-size="15" font-weight="bold">CONTRIBUTION HIGHWAY</text>
  <text x="852" y="30" text-anchor="end" fill="#00f5d4" font-family="Courier New, monospace" font-size="14">{d["total_contribs"]} THIS YEAR</text>
  <line x1="48" y1="38" x2="852" y2="38" stroke="#ff2e93" stroke-width="1.5"/>
  {cells}
  <!-- Highway + Animated Retro Car -->
  <rect y="150" width="900" height="55" fill="#120822"/>
  <line x1="0" y1="150" x2="900" y2="150" stroke="#00f5d4" stroke-width="1.5"/>
  <line x1="0" y1="178" x2="900" y2="178" stroke="#ffb703" stroke-width="2" stroke-dasharray="18 14"/>
  <g>
    <rect x="0" y="158" width="54" height="14" rx="4" fill="#ff2e93"/>
    <rect x="10" y="152" width="28" height="8" rx="2" fill="#00f5d4"/>
    <circle cx="12" cy="173" r="5" fill="#111" stroke="#fff" stroke-width="1.5"/>
    <circle cx="42" cy="173" r="5" fill="#111" stroke="#fff" stroke-width="1.5"/>
    <animateTransform attributeName="transform" type="translate" from="-70 0" to="920 0" dur="7s" repeatCount="indefinite"/>
  </g>
</svg>'''
    open(f"{OUT_DIR}/contrib.svg", "w", encoding="utf-8").write(svg)


if __name__ == "__main__":
    data = fetch_github_data()
    make_hero()
    make_stats(data)
    make_project_cards()
    make_contrib(data)
    print("Generated all Vice City SVGs in assets/")

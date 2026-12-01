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
        (
            "card_bdr", "MISSION 01", "AI BDR AGENT", "Lead Gen · Outreach Bot", "#ff2e93",
            """
            <!-- Bot Head + Radar + Outreach Mail -->
            <rect x="75" y="52" width="60" height="44" rx="6" fill="#1e1038" stroke="#ff2e93" stroke-width="2"/>
            <circle cx="93" cy="72" r="6" fill="#00f5d4"/><circle cx="117" cy="72" r="6" fill="#00f5d4"/>
            <line x1="105" y1="42" x2="105" y2="52" stroke="#ffb703" stroke-width="2"/>
            <circle cx="105" cy="40" r="3" fill="#ffb703"/>
            <rect x="65" y="106" width="34" height="24" rx="2" fill="#0d0618" stroke="#00f5d4" stroke-width="1.5"/>
            <polyline points="65,106 82,119 99,106" fill="none" stroke="#00f5d4" stroke-width="1.5"/>
            <circle cx="130" cy="118" r="13" fill="none" stroke="#ffb703" stroke-width="1.5"/>
            <circle cx="130" cy="118" r="5" fill="#ff2e93"/>
            """
        ),
        (
            "card_kainote", "MISSION 02", "KAINOTE", "Personal AI Workspace", "#00f5d4",
            """
            <!-- Multi-Agent Workspace: Notes + Calendar + AI Hub -->
            <rect x="52" y="48" width="48" height="38" rx="3" fill="#1e1038" stroke="#00f5d4" stroke-width="1.5"/>
            <line x1="60" y1="60" x2="90" y2="60" stroke="#ffb703" stroke-width="2"/>
            <line x1="60" y1="70" x2="84" y2="70" stroke="#fff" stroke-width="1.5"/>
            <rect x="110" y="48" width="48" height="38" rx="3" fill="#1e1038" stroke="#ff2e93" stroke-width="1.5"/>
            <rect x="118" y="57" width="8" height="8" fill="#00f5d4"/><rect x="130" y="57" width="8" height="8" fill="#ffb703"/>
            <rect x="142" y="57" width="8" height="8" fill="#ff2e93"/><rect x="118" y="69" width="8" height="8" fill="#fff"/>
            <rect x="52" y="94" width="106" height="40" rx="4" fill="#1e1038" stroke="#ffb703" stroke-width="1.5"/>
            <circle cx="105" cy="114" r="11" fill="#ff2e93"/>
            <text x="105" y="118" text-anchor="middle" fill="#fff" font-family="Courier New" font-size="11" font-weight="bold">AI</text>
            """
        ),
        (
            "card_report", "MISSION 03", "REPORT GEN", "Automated Docs · LLM", "#ffb703",
            """
            <!-- Automated Document Sheet -->
            <rect x="70" y="46" width="70" height="88" rx="3" fill="#1e1038" stroke="#ffb703" stroke-width="2"/>
            <rect x="82" y="58" width="32" height="6" fill="#ff2e93"/>
            <line x1="82" y1="74" x2="128" y2="74" stroke="#00f5d4" stroke-width="2"/>
            <line x1="82" y1="86" x2="128" y2="86" stroke="#fff" stroke-width="1.5"/>
            <line x1="82" y1="98" x2="118" y2="98" stroke="#fff" stroke-width="1.5"/>
            <circle cx="126" cy="118" r="10" fill="#00f5d4"/>
            <text x="126" y="122" text-anchor="middle" fill="#0d0618" font-family="Courier New" font-size="12" font-weight="bold">✓</text>
            """
        ),
        (
            "card_med", "MISSION 04", "MED TRANSCRIBE", "Live Voice · DeepGram", "#fb5607",
            """
            <!-- Medical Cross + Live Audio Waveform -->
            <rect x="97" y="46" width="16" height="36" fill="#ff2e93"/>
            <rect x="87" y="56" width="36" height="16" fill="#ff2e93"/>
            <rect x="55" y="94" width="100" height="38" rx="4" fill="#1e1038" stroke="#00f5d4" stroke-width="1.5"/>
            <line x1="70" y1="113" x2="70" y2="113" stroke="#ffb703" stroke-width="3"/>
            <line x1="80" y1="104" x2="80" y2="122" stroke="#00f5d4" stroke-width="3"/>
            <line x1="90" y1="99" x2="90" y2="127" stroke="#ff2e93" stroke-width="3"/>
            <line x1="100" y1="106" x2="100" y2="120" stroke="#ffb703" stroke-width="3"/>
            <line x1="110" y1="98" x2="110" y2="128" stroke="#00f5d4" stroke-width="3"/>
            <line x1="120" y1="105" x2="120" y2="121" stroke="#ff2e93" stroke-width="3"/>
            <line x1="130" y1="108" x2="130" y2="118" stroke="#ffb703" stroke-width="3"/>
            """
        ),
    ]
    for fname, tag, title, stack, accent, art in cards:
        svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 210 210" width="210" height="210">
  <rect width="210" height="210" rx="8" fill="#140826" stroke="{accent}" stroke-width="2"/>
  <rect x="12" y="12" width="186" height="22" rx="3" fill="#0d0618"/>
  <text x="105" y="27" text-anchor="middle" fill="{accent}" font-family="Courier New, monospace" font-size="11" font-weight="bold">{tag}</text>
  {art}
  <text x="105" y="166" text-anchor="middle" fill="#ffffff" font-family="Courier New, monospace" font-size="14" font-weight="bold">{title}</text>
  <text x="105" y="186" text-anchor="middle" fill="#00f5d4" font-family="Courier New, monospace" font-size="10">{stack}</text>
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

def make_bio_impact():
    svg = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 250" width="900" height="250">
  <rect width="900" height="250" fill="#0d0618"/>
  <!-- Left Card: Player Dossier -->
  <rect x="10" y="10" width="465" height="230" rx="6" fill="#140826" stroke="#00f5d4" stroke-width="1.5"/>
  <text x="28" y="36" fill="#00f5d4" font-family="Courier New, monospace" font-size="14" font-weight="bold">🧭 PLAYER DOSSIER // ABOUT ME</text>
  <line x1="28" y1="45" x2="455" y2="45" stroke="#2d1254" stroke-width="1"/>
  <g font-family="Courier New, monospace" font-size="11.5" fill="#e0d7ff">
    <text x="28" y="68">🎓 Final-Yr B.E. AI &amp; ML @ APSIT, Mumbai Univ</text>
    <text x="28" y="92">💼 DL Intern @ <tspan fill="#ffb703" font-weight="bold">UptoSkills</tspan> (Prod ML Pipelines)</text>
    <text x="28" y="116">🧩 Building <tspan fill="#00f5d4" font-weight="bold">KaiNote</tspan> (Multi-Agent Workspace)</text>
    <text x="28" y="140">🌱 Focus: <tspan fill="#ff2e93" font-weight="bold">LLM Eng → Agents → Prod AI</tspan></text>
    <text x="28" y="164">🗣️ English · Hindi · Marathi</text>
  </g>
  <rect x="28" y="184" width="427" height="36" rx="4" fill="#0d0618" stroke="#ff2e93" stroke-width="1.2"/>
  <text x="241" y="207" text-anchor="middle" fill="#ffb703" font-family="Courier New, monospace" font-size="13" font-weight="bold">BUILD → BREAK → UNDERSTAND → IMPROVE 🚀</text>

  <!-- Right Card: Impact Achievements -->
  <rect x="490" y="10" width="400" height="230" rx="6" fill="#140826" stroke="#ff2e93" stroke-width="1.5"/>
  <text x="508" y="36" fill="#ff2e93" font-family="Courier New, monospace" font-size="14" font-weight="bold">🏆 MISSION IMPACT</text>
  <line x1="508" y1="45" x2="872" y2="45" stroke="#2d1254" stroke-width="1"/>

  <rect x="508" y="58" width="364" height="48" rx="4" fill="#1e1038"/>
  <text x="520" y="77" fill="#ffb703" font-family="Courier New, monospace" font-size="13" font-weight="bold">-28% WORD ERROR RATE</text>
  <text x="520" y="95" fill="#cfc7e8" font-family="Courier New, monospace" font-size="11">Faster-Whisper STT tuning @ UptoSkills</text>

  <rect x="508" y="116" width="364" height="48" rx="4" fill="#1e1038"/>
  <text x="520" y="135" fill="#00f5d4" font-family="Courier New, monospace" font-size="13" font-weight="bold">-57% HALLUCINATION RATE</text>
  <text x="520" y="153" fill="#cfc7e8" font-family="Courier New, monospace" font-size="11">RAG retrieval grounding &amp; prompt design</text>

  <rect x="508" y="174" width="364" height="48" rx="4" fill="#1e1038"/>
  <text x="520" y="193" fill="#ff2e93" font-family="Courier New, monospace" font-size="13" font-weight="bold">SOLO MULTI-AGENT SYSTEM</text>
  <text x="520" y="211" fill="#cfc7e8" font-family="Courier New, monospace" font-size="11">KaiNote: Notes, Tasks &amp; Calendar via LangGraph</text>
</svg>'''
    open(f"{OUT_DIR}/bio_impact.svg", "w", encoding="utf-8").write(svg)


if __name__ == "__main__":
    data = fetch_github_data()
    make_hero()
    make_stats(data)
    make_project_cards()
    make_contrib(data)
    make_bio_impact()
    print("Generated all Vice City SVGs in assets/")

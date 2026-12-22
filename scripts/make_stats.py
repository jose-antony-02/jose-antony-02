"""Builds assets/stats.svg from the GitHub API. Used by the daily workflow; no third-party service."""
import json
import os
import subprocess
import sys
import urllib.request
from xml.sax.saxutils import escape as esc

LOGIN = "jose-antony-02"
OUT = sys.argv[1] if len(sys.argv) > 1 else "assets/stats.svg"
FONT = "'Segoe UI', -apple-system, 'Helvetica Neue', Arial, sans-serif"
BG1, BG2, TXT, MUTED = "#111733", "#0b1022", "#f1f5ff", "#9aa6cf"
ACCENTS = ["#2dd4bf", "#8b5cf6", "#f5c542", "#38bdf8"]

query = """query($login:String!){user(login:$login){
 contributionsCollection{contributionCalendar{totalContributions}}
 pullRequests(states:MERGED){totalCount}
 repositories(privacy:PUBLIC, ownerAffiliations:OWNER, isFork:false, first:100){totalCount
  nodes{ci:object(expression:"HEAD:.github/workflows"){__typename} languages(first:8, orderBy:{field:SIZE,direction:DESC}){edges{size node{name color}}}}}}}"""
token = os.environ.get("GH_TOKEN") or os.environ.get("GITHUB_TOKEN")
if token:  # inside GitHub Actions
    req = urllib.request.Request("https://api.github.com/graphql", json.dumps({"query": query, "variables": {"login": LOGIN}}).encode(),
                                 {"Authorization": f"bearer {token}", "Content-Type": "application/json"})
    raw = urllib.request.urlopen(req).read()
else:  # local run: let the gh CLI authenticate
    raw = subprocess.check_output(["gh", "api", "graphql", "-f", f"query={query}", "-F", f"login={LOGIN}"])
u = json.loads(raw)["data"]["user"]

contrib = u["contributionsCollection"]["contributionCalendar"]["totalContributions"]
prs = u["pullRequests"]["totalCount"]
repos = u["repositories"]["totalCount"]
# Programming languages only: markup and shell glue are skipped, notebook output inflates byte counts,
# and Power Query (M) is misdetected as Wolfram Language
SKIP = {"Jupyter Notebook", "Wolfram Language", "HTML", "CSS", "Batchfile"}
ci_repos = sum(1 for r in u["repositories"]["nodes"] if r["ci"])
langs = {}
for r in u["repositories"]["nodes"]:
    for e in r["languages"]["edges"]:
        n = e["node"]
        if n["name"] in SKIP:
            continue
        langs.setdefault(n["name"], [0, n["color"] or "#8b949e"])[0] += e["size"]
total = sum(v[0] for v in langs.values()) or 1
top = sorted(langs.items(), key=lambda kv: -kv[1][0])[:6]
other = total - sum(v[0] for _, v in top)

W = 830
tiles = [("Contributions, last 12 months", f"{contrib}"), ("Pull requests merged", f"{prs}"),
         ("Public repositories", f"{repos}"), ("Repos with automated CI", f"{ci_repos}")]
tw_ = (W - 3 * 16) / 4
body = f'<defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{BG1}"/><stop offset="1" stop-color="{BG2}"/></linearGradient></defs>'
for i, (label, val) in enumerate(tiles):
    x, c = i * (tw_ + 16), ACCENTS[i]
    body += (f'<rect x="{x+.5}" y=".5" width="{tw_-1}" height="88" rx="14" fill="url(#g)" stroke="{c}" stroke-opacity=".4"/>'
             f'<rect x="{x}" y="0" width="{tw_}" height="4" rx="2" fill="{c}" fill-opacity=".85"/>'
             f'<text x="{x+20}" y="52" fill="{c}" font-size="34" font-weight="800">{esc(val)}</text>'
             f'<text x="{x+20}" y="74" fill="{MUTED}" font-size="12">{esc(label)}</text>')
y0 = 104
body += f'<rect x=".5" y="{y0+.5}" width="{W-1}" height="104" rx="14" fill="url(#g)" stroke="#8b5cf6" stroke-opacity=".4"/>'
body += f'<text x="22" y="{y0+30}" fill="{TXT}" font-size="13" font-weight="800" letter-spacing="1.2">MOST USED PROGRAMMING LANGUAGES</text>'
x, bar_w = 22, W - 44
body += f'<clipPath id="c"><rect x="22" y="{y0+42}" width="{bar_w}" height="10" rx="5"/></clipPath><g clip-path="url(#c)">'
for name, (size, color) in top:
    seg = bar_w * size / total
    body += f'<rect x="{x}" y="{y0+42}" width="{seg+0.5}" height="10" fill="{color}"/>'
    x += seg
if other > 0:
    body += f'<rect x="{x}" y="{y0+42}" width="{W-22-x}" height="10" fill="#586086"/>'
body += '</g>'
lx, ly = 22, y0 + 78
for name, (size, color) in top:
    label = f"{name} {100*size/total:.0f}%"
    body += f'<circle cx="{lx+5}" cy="{ly-4}" r="5" fill="{color}"/><text x="{lx+16}" y="{ly}" fill="{MUTED}" font-size="12">{esc(label)}</text>'
    lx += 16 + len(label) * 6.6 + 16
H = y0 + 104
svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" font-family="{FONT}" '
       f'aria-label="GitHub activity: {contrib} contributions in the last year, {prs} merged pull requests, {repos} public repositories">'
       f'<title>GitHub activity</title>{body}</svg>')
os.makedirs(os.path.dirname(OUT) or ".", exist_ok=True)
open(OUT, "w", encoding="utf-8").write(svg)
print("stats:", contrib, prs, repos, [(n, round(100*v[0]/total)) for n, v in top])

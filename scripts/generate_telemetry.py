#!/usr/bin/env python3
"""Generate assets/telemetry-card.svg from local streak stats and GitHub API."""

from __future__ import annotations

import json
import os
import re
import urllib.error
import urllib.request
from collections import Counter
from datetime import datetime, timedelta, timezone
from pathlib import Path
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parent.parent
STREAK_SVG = ROOT / "profile" / "streak.svg"
OUT_SVG = ROOT / "assets" / "telemetry-card.svg"
USERNAME = os.environ.get("GITHUB_ACTOR_OVERRIDE") or os.environ.get("GITHUB_REPOSITORY_OWNER") or "gangasagar5928"

LANG_COLORS = {
    "Python": "#3572A5",
    "Kotlin": "#A97BFF",
    "Dart": "#00B4AB",
    "C++": "#f34b7d",
    "C": "#555555",
    "TypeScript": "#3178c6",
    "JavaScript": "#f1e05a",
    "HTML": "#e34c26",
    "Jupyter Notebook": "#DA5B0B",
    "Shell": "#89e051",
    "Rust": "#dea584",
    "Go": "#00ADD8",
}

FALLBACK_DESCS = {
    "FrostCapsule": "Privacy-first Android Sound Capsule (Kotlin / AGSL)",
    "faujiniwas": "Defence housing & relocation PWA (React 19 / Flutter)",
    "ZOG-AI": "Aerospace ADCS radiation fault-tolerance runtime",
    "Dharma-Daily": "Offline Vedic Panchang & 360KB+ scriptural reader",
    "Eloqui": "Offline AI speaking coach via llama.cpp & Whisper",
    "Campus_Mate-AI": "Fetch.ai uAgents academic & placement twin",
    "agastya-galvanic-system": "Earthen primary battery & micro-electrolyzer",
    "NIRDHVANI": "Tactical throat-piezo ANC comms (ESP32 / TinyML)",
    "VARUNA-SDS": "Subsea software-defined sonar (STM32 DMA/DAC)",
    "ScrapMandi": "B2B scrap exchange with Razorpay escrow",
    "scriptus-pr-club": "GCET PR Club site & showcase (Next.js 14 / CF Workers)",
    "GEI-Portal-Campus-Resource-Event-Management": "GCET campus resource & 21-club event portal",
    "gangasagar5928.github.io": "Personal engineering portfolio & patent index",
}


def parse_streak_svg(path: Path) -> dict[str, str]:
    """Extract total contributions, current streak, and longest streak from streak.svg."""
    defaults = {"contributions": "2,562", "current_streak": "282", "longest_streak": "282"}
    if not path.exists():
        return defaults
    raw = path.read_text(encoding="utf-8", errors="ignore")

    def extract(pattern: str) -> str | None:
        m = re.search(pattern, raw)
        return m.group(1).strip() if m else None

    total = extract(r"Total Contributions big number[\s\S]*?<text[^>]+>\s*([\d,]+)")
    curr = extract(r"Current Streak big number[\s\S]*?<text[^>]+>\s*([\d,]+)")
    longest = extract(r"Longest Streak big number[\s\S]*?<text[^>]+>\s*([\d,]+)")
    return {
        "contributions": total or defaults["contributions"],
        "current_streak": curr or defaults["current_streak"],
        "longest_streak": longest or defaults["longest_streak"],
    }


def parse_int(val: str) -> int:
    """Convert comma-formatted integer string to int."""
    digits = re.sub(r"[^\d]", "", val or "")
    return int(digits) if digits else 0


def gh_get(url: str) -> dict | list | None:
    """Fetch JSON from GitHub REST API using GITHUB_TOKEN if set."""
    headers = {
        "Accept": "application/vnd.github+json",
        "User-Agent": f"{USERNAME}-telemetry-generator",
    }
    token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
    if token:
        headers["Authorization"] = f"Bearer {token}"
    req = urllib.request.Request(url, headers=headers)
    try:
        with urllib.request.urlopen(req, timeout=15) as resp:
            return json.loads(resp.read().decode("utf-8"))
    except (urllib.error.URLError, TimeoutError, json.JSONDecodeError):
        return None


def gh_graphql(query: str) -> dict | None:
    """Query GitHub GraphQL API when token is available."""
    token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
    if not token:
        return None
    headers = {
        "Accept": "application/vnd.github+json",
        "Authorization": f"Bearer {token}",
        "Content-Type": "application/json",
        "User-Agent": f"{USERNAME}-telemetry-generator",
    }
    payload = json.dumps({"query": query}).encode("utf-8")
    req = urllib.request.Request("https://api.github.com/graphql", data=payload, headers=headers, method="POST")
    try:
        with urllib.request.urlopen(req, timeout=15) as resp:
            data = json.loads(resp.read().decode("utf-8"))
            return data.get("data") if isinstance(data, dict) else None
    except (urllib.error.URLError, TimeoutError, json.JSONDecodeError):
        return None


def fmt_date(iso_str: str | None) -> str:
    """Format ISO8601 timestamp as 'DD Mon'."""
    if not iso_str:
        return "Active"
    try:
        dt = datetime.fromisoformat(iso_str.replace("Z", "+00:00"))
        return dt.strftime("%d %b")
    except ValueError:
        return "Active"


def truncate(text: str, limit: int) -> str:
    """Truncate text cleanly to fit SVG width."""
    clean = " ".join(text.split())
    if len(clean) <= limit:
        return clean
    return clean[: limit - 1].rstrip() + "…"


def build_svg() -> str:
    """Assemble telemetry SVG string."""
    streak = parse_streak_svg(STREAK_SVG)
    user_data = gh_get(f"https://api.github.com/users/{USERNAME}") or {}
    repos_data = gh_get(f"https://api.github.com/users/{USERNAME}/repos?per_page=100&sort=pushed")

    gql_data = gh_graphql(
        f'query {{ user(login: "{USERNAME}") {{ '
        "contributionsCollection { contributionCalendar { totalContributions } } "
        "repositories(privacy: PUBLIC) { totalCount } } }"
    )

    saved_contribs = parse_int(streak["contributions"])
    gql_contribs = (
        gql_data.get("user", {})
        .get("contributionsCollection", {})
        .get("contributionCalendar", {})
        .get("totalContributions", 0)
        if gql_data
        else 0
    )
    display_contribs = f"{max(saved_contribs, int(gql_contribs or 0)):,}"

    if not isinstance(repos_data, list):
        repos_data = []

    public_repos = [r for r in repos_data if not r.get("private", False)]
    gql_repo_count = gql_data.get("user", {}).get("repositories", {}).get("totalCount") if gql_data else None
    repo_count = gql_repo_count or user_data.get("public_repos") or len(public_repos) or 18
    total_stars = sum(int(r.get("stargazers_count", 0)) for r in public_repos)

    # Top languages across non-fork public repos
    lang_counts: Counter[str] = Counter()
    for r in public_repos:
        if r.get("fork"):
            continue
        lang = r.get("language")
        if lang:
            lang_counts[lang] += 1
    top_langs = lang_counts.most_common(5)
    total_lang_repos = sum(c for _, c in top_langs) or 1

    # Recent active public project repos (skip profile README repo itself)
    active_repos = [
        r for r in public_repos
        if r.get("name") not in {USERNAME, f"{USERNAME}.github.io"} and not r.get("fork")
    ]
    active_repos.sort(key=lambda r: r.get("pushed_at") or "", reverse=True)
    recent_4 = active_repos[:4]

    if not recent_4:
        recent_4 = [
            {"name": "FrostCapsule", "language": "Kotlin", "pushed_at": "2026-12-31T07:55:21Z", "description": FALLBACK_DESCS["FrostCapsule"]},
            {"name": "Dharma-Daily", "language": "Dart", "pushed_at": "2026-12-28T18:47:28Z", "description": FALLBACK_DESCS["Dharma-Daily"]},
            {"name": "faujiniwas", "language": "HTML", "pushed_at": "2026-12-23T07:01:40Z", "description": FALLBACK_DESCS["faujiniwas"]},
            {"name": "scriptus-pr-club", "language": "TypeScript", "pushed_at": "2026-12-22T20:46:47Z", "description": FALLBACK_DESCS["scriptus-pr-club"]},
        ]

    # Language bar geometry (width = 408px inside left panel)
    bar_x = 34
    bar_y = 158
    bar_w = 408
    bar_segments = []
    legend_items = []
    cursor_x = float(bar_x)
    for idx, (lang, count) in enumerate(top_langs):
        seg_w = (count / total_lang_repos) * bar_w
        if idx == len(top_langs) - 1:
            seg_w = (bar_x + bar_w) - cursor_x
        color = LANG_COLORS.get(lang, "#A9FEF7")
        bar_segments.append(
            f'<rect x="{cursor_x:.1f}" y="{bar_y}" width="{max(seg_w, 2):.1f}" height="8" fill="{color}"/>'
        )
        cursor_x += seg_w

    lx = 34
    for lang, count in top_langs[:4]:
        color = LANG_COLORS.get(lang, "#A9FEF7")
        pct = round((count / total_lang_repos) * 100)
        label = "Jupyter" if lang == "Jupyter Notebook" else lang
        legend_items.append(
            f'<circle cx="{lx + 4}" cy="183" r="3.5" fill="{color}"/>'
            f'<text x="{lx + 12}" y="187" class="mono" font-size="10.5" fill="#CBD5E1">{escape(label)} {pct}%</text>'
        )
        lx += 102

    # Recent project rows inside right panel
    repo_rows = []
    for idx, repo in enumerate(recent_4):
        y = 58 + idx * 38
        name = repo.get("name", "project")
        lang = repo.get("language") or "Code"
        color = LANG_COLORS.get(lang, "#A9FEF7")
        pushed = fmt_date(repo.get("pushed_at"))
        raw_desc = repo.get("description") or FALLBACK_DESCS.get(name, "Engineering & R&D repository")
        desc = truncate(raw_desc, 54)

        repo_rows.append(
            f"""
    <g transform="translate(504, {y})">
      <rect x="0" y="0" width="424" height="32" rx="7" fill="#18172b" stroke="#2a2847" stroke-width="1"/>
      <circle cx="15" cy="16" r="4" fill="{color}"/>
      <text x="27" y="14" class="mono" font-size="11.5" font-weight="700" fill="#F8FAFC">{escape(truncate(name, 22))}</text>
      <text x="27" y="26" class="sans" font-size="10" fill="#94A3B8">{escape(desc)}</text>
      <rect x="358" y="7" width="56" height="18" rx="5" fill="#121122" stroke="{color}" stroke-opacity="0.45"/>
      <text x="386" y="19" text-anchor="middle" class="mono" font-size="9.5" fill="#A9FEF7">{escape(pushed)}</text>
    </g>"""
        )

    ist = timezone(timedelta(hours=5, minutes=30))
    now_ist = datetime.now(ist).strftime("%d %b %Y · %H:%M IST")

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 222" width="960" height="222" role="img" aria-label="Live GitHub Engineering Telemetry for {escape(USERNAME)}">
  <defs>
    <linearGradient id="telBg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#11101d"/>
      <stop offset="100%" stop-color="#161527"/>
    </linearGradient>
    <clipPath id="langBarClip">
      <rect x="34" y="158" width="408" height="8" rx="4"/>
    </clipPath>
  </defs>
  <style>
    .sans {{ font-family: 'Segoe UI', system-ui, -apple-system, BlinkMacSystemFont, Roboto, sans-serif; }}
    .mono {{ font-family: 'JetBrains Mono', 'Cascadia Code', Consolas, ui-monospace, monospace; }}
    @keyframes blinkLive {{
      0%, 100% {{ opacity: 1; }}
      50% {{ opacity: 0.3; }}
    }}
    .live-dot {{ animation: blinkLive 1.8s ease-in-out infinite; }}
  </style>

  <!-- Outer Container -->
  <rect x="2" y="2" width="956" height="218" rx="14" fill="url(#telBg)" stroke="#2b294a" stroke-width="1.2"/>

  <!-- Left Panel: Live Telemetry -->
  <rect x="14" y="14" width="450" height="194" rx="10" fill="#141321" stroke="#FE428E" stroke-opacity="0.35" stroke-width="1"/>
  <circle cx="32" cy="34" r="4.5" fill="#FE428E" class="live-dot"/>
  <text x="45" y="38" class="mono" font-size="11.5" font-weight="700" fill="#FE428E" letter-spacing="0.8">LIVE TELEMETRY</text>
  <text x="444" y="38" text-anchor="end" class="mono" font-size="10" fill="#64748B">{escape(now_ist)}</text>

  <!-- 4 Metric Boxes -->
  <g transform="translate(30, 56)">
    <rect x="0" y="0" width="98" height="68" rx="8" fill="#1a192e" stroke="#2d2b4e"/>
    <text x="49" y="30" text-anchor="middle" class="mono" font-size="20" font-weight="800" fill="#FE428E">{escape(display_contribs)}</text>
    <text x="49" y="50" text-anchor="middle" class="sans" font-size="10.5" fill="#A9FEF7">Contributions</text>

    <rect x="106" y="0" width="98" height="68" rx="8" fill="#1a192e" stroke="#2d2b4e"/>
    <text x="155" y="30" text-anchor="middle" class="mono" font-size="20" font-weight="800" fill="#F8D847">{escape(streak['current_streak'])}d</text>
    <text x="155" y="50" text-anchor="middle" class="sans" font-size="10.5" fill="#A9FEF7">Day Streak</text>

    <rect x="212" y="0" width="98" height="68" rx="8" fill="#1a192e" stroke="#2d2b4e"/>
    <text x="261" y="30" text-anchor="middle" class="mono" font-size="20" font-weight="800" fill="#00E5FF">{repo_count}</text>
    <text x="261" y="50" text-anchor="middle" class="sans" font-size="10.5" fill="#A9FEF7">Public Repos</text>

    <rect x="318" y="0" width="98" height="68" rx="8" fill="#1a192e" stroke="#2d2b4e"/>
    <text x="367" y="30" text-anchor="middle" class="mono" font-size="20" font-weight="800" fill="#00FF9C">{total_stars}</text>
    <text x="367" y="50" text-anchor="middle" class="sans" font-size="10.5" fill="#A9FEF7">Total Stars</text>
  </g>

  <!-- Repo Language Mix Bar -->
  <text x="34" y="147" class="mono" font-size="10.5" font-weight="600" fill="#94A3B8">PRIMARY LANGUAGES ACROSS PUBLIC REPOS</text>
  <g clip-path="url(#langBarClip)">
    {"".join(bar_segments)}
  </g>
  {"".join(legend_items)}

  <!-- Right Panel: Active Build Pulse -->
  <rect x="484" y="14" width="462" height="194" rx="10" fill="#141321" stroke="#00E5FF" stroke-opacity="0.35" stroke-width="1"/>
  <circle cx="504" cy="34" r="4.5" fill="#00E5FF" class="live-dot"/>
  <text x="517" y="38" class="mono" font-size="11.5" font-weight="700" fill="#00E5FF" letter-spacing="0.8">RECENT BUILD PULSE</text>
  <text x="928" y="38" text-anchor="end" class="mono" font-size="10" fill="#64748B">github.com/{escape(USERNAME)}</text>
  {"".join(repo_rows)}
</svg>
"""


def main() -> None:
    OUT_SVG.parent.mkdir(parents=True, exist_ok=True)
    OUT_SVG.write_text(build_svg(), encoding="utf-8")
    print(f"Generated {OUT_SVG}")


if __name__ == "__main__":
    main()

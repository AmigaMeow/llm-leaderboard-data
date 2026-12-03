#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""17NAS LLM Leaderboard generator.

Upstream terms constraint: only LMArena (human preference) and OpenRouter
(pricing/context) fields are used. Artificial Analysis data may not be
redistributed per its Terms of Use, so no aa_* field is emitted here or by
the public API.
"""
from __future__ import annotations
import argparse, json, os, urllib.request
from datetime import datetime, timezone

API_DEFAULT = "https://17nas.com/api/public/llm-leaderboard.php"
UA = "17nas-llm-leaderboard/1.0 (+https://17nas.com)"
MEDALS = {1: "\U0001F947", 2: "\U0001F948", 3: "\U0001F949"}
SNAPSHOT_DATE = ""

def fetch(url, timeout=90):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return json.load(r)

def money(v):
    if v is None:
        return "-"
    try:
        v = float(v)
    except (TypeError, ValueError):
        return str(v)
    if v == 0:
        return "free"
    if v < 0.01:
        return "$%.4f" % v
    if v < 1:
        return "$%.3f" % v
    return "$%.2f" % v

def num(v, nd=1):
    if v is None:
        return "-"
    try:
        return ("{:,.%df}" % nd).format(float(v))
    except (TypeError, ValueError):
        return str(v)

def integer(v):
    if v is None:
        return "-"
    try:
        return "{:,}".format(int(v))
    except (TypeError, ValueError):
        return str(v)

def ctx(v):
    if v is None:
        return "-"
    try:
        v = int(v)
    except (TypeError, ValueError):
        return str(v)
    if v >= 1000000:
        return "%.1fM" % (v / 1000000.0)
    if v >= 1000:
        return "%dK" % (v // 1000)
    return str(v)

def weights(m):
    return "open" if m.get("open_weights") else "closed"

def blended_price(m):
    pin, pout = m.get("price_in"), m.get("price_out")
    if pin is None or pout is None:
        return None
    try:
        return (3.0 * float(pin) + float(pout)) / 4.0
    except (TypeError, ValueError):
        return None

# 注：曾用「Arena 分数 ÷ 混合价格」做性价比榜，实测与价格榜 86% 同序
# （Arena 跨距仅 6.4%，价格跨距 338 倍，比值被价格主导），故弃用，
# 改为按预算分档取最强者（见 view_budget）。

def delta_cell(cur, prev):
    if prev is None:
        return "NEW"
    d = prev - cur
    if d > 0:
        return "UP%d" % d
    if d < 0:
        return "DOWN%d" % abs(d)
    return "-"

def view_agents(models):
    return [m for m in models if m.get("agent_score") is not None], lambda m: float(m["agent_score"])

def view_all(models):
    return [m for m in models if m.get("arena_score") is not None], lambda m: m["arena_score"]

def view_price(models):
    return [m for m in models if blended_price(m) is not None], None


# 预算分档：回答「我预算 $X/百万 token，该选哪个？」
BUDGET_BANDS = [
    (0.0, 0.10),
    (0.10, 0.25),
    (0.25, 0.50),
    (0.50, 1.00),
    (1.00, 3.00),
    (3.00, 10.00),
    (10.00, float("inf")),
]


def band_label(lo, hi):
    if hi == float("inf"):
        return "$%.0f+" % lo
    return "$%.2f–%.2f" % (lo, hi)


def view_budget(models):
    """每档预算里 Arena 分数最高的模型。"""
    pool = [m for m in models if m.get("arena_score") is not None and blended_price(m)]
    picks = []
    for lo, hi in BUDGET_BANDS:
        band = [m for m in pool if lo <= blended_price(m) < hi]
        if not band:
            continue
        band.sort(key=lambda m: m["arena_score"], reverse=True)
        picks.append((lo, hi, band[0]))
    return picks, None

def view_ctx(models):
    return [m for m in models if m.get("context_length") is not None], lambda m: m["context_length"]

def view_open(models):
    return [m for m in models if m.get("open_weights") and m.get("arena_score") is not None], lambda m: m["arena_score"]

VIEWS = [
    ("agents", "Agents (arena.ai task success rate)", view_agents, "arena.ai Agents task success rate (%) with 95% CI, CC BY 4.0."),
    ("all",   "Overall (Arena human preference)", view_all,   "LMArena Bradley-Terry score."),
    ("budget", "Pick by budget", view_budget,
     "Strongest model in each price band. 'Gap to #1' shows how many Arena points you give up versus the top model overall."),
    ("price", "Lowest price", view_price, "Sorted by blended price ascending."),
    ("ctx",   "Long context", view_ctx,  "Sorted by maximum context window."),
    ("open",  "Open weights", view_open, "Open-weight models only, by Arena score."),
]

COLS = {
    "agents": ["#", "Model", "Org", "Variant", "Success Rate", "95% CI", "Sessions", "Change"],
    "all":   ["#", "Model", "Org", "Weights", "Arena", "95% CI", "Votes", "Change"],
    "budget": ["Budget", "Strongest model", "Org", "Weights", "Arena", "Gap to #1", "Blended price"],
    "price": ["#", "Model", "Org", "Weights", "Blended", "Input", "Output", "Change"],
    "ctx":   ["#", "Model", "Org", "Weights", "Context", "Arena", "Blended", "Change"],
    "open":  ["#", "Model", "Org", "License", "Arena", "Votes", "Context", "Change"],
}

def sort_rows(rows, key, keyfn):
    if key == "price":
        rows.sort(key=blended_price)
    elif keyfn:
        rows.sort(key=keyfn, reverse=True)
    return rows

def render_budget(title, desc, picks, best_score):
    cols = COLS["budget"]
    out = ["| " + " | ".join(cols) + " |",
           "|" + "|".join([":---", ":---", ":---", ":---", "---:", "---:", "---:"]) + "|"]
    for lo, hi, m in picks:
        bp = blended_price(m)
        gap = best_score - float(m["arena_score"])
        out.append("| %s | %s | %s | %s | %s | %s | %s |" % (
            band_label(lo, hi),
            m.get("display_name") or m.get("id"),
            m.get("org") or "-",
            "open" if m.get("open_weights") else "closed",
            num(m.get("arena_score")),
            ("%.1f" % gap) if gap > 0 else "—",
            money(bp),
        ))
    nl = chr(10)
    header = "# " + title + nl + nl + "> " + desc + nl + nl
    header += "> Snapshot: " + SNAPSHOT_DATE + " | " + str(len(picks)) + " price bands" + nl + nl
    return header + nl.join(out) + nl


def render_view(key, title, fn, desc, models, prev_ranks, limit):
    if key == "budget":
        picks, _ = fn(models)
        best = max((float(m["arena_score"]) for _, _, m in picks), default=0.0)
        return render_budget(title, desc, picks, best)
    rows, keyfn = fn(models)
    rows = sort_rows(rows, key, keyfn)[:limit]
    cols = COLS[key]
    out = ["| " + " | ".join(cols) + " |"]
    out.append("|" + "|".join(["---:"] + [":---"] * (len(cols) - 2) + ["---:"]) + "|")
    prev = prev_ranks.get(key, {})
    for i, m in enumerate(rows, 1):
        rank_txt = MEDALS.get(i, str(i))
        name = m.get("display_name") or m.get("id")
        org = m.get("org") or "-"
        w = weights(m)
        dl = delta_cell(i, prev.get(m.get("id")))
        if key == "agents":
            ci = "-"
            if m.get("agent_ci_low") is not None and m.get("agent_ci_high") is not None:
                ci = "%.1f%% ~ %.1f%%" % (float(m["agent_ci_low"]), float(m["agent_ci_high"]))
            sc = "%.2f%%" % float(m["agent_score"]) if m.get("agent_score") is not None else "-"
            row = [rank_txt, name, org, m.get("agent_variant") or "-", sc, ci, integer(m.get("agent_sessions")), dl]
        elif key == "all":
            ci = "-"
            if m.get("arena_ci_low") is not None and m.get("arena_ci_high") is not None:
                ci = "%.0f ~ %.0f" % (m["arena_ci_low"], m["arena_ci_high"])
            row = [rank_txt, name, org, w, num(m.get("arena_score")), ci, integer(m.get("arena_votes")), dl]
        elif key == "price":
            row = [rank_txt, name, org, w, money(blended_price(m)), money(m.get("price_in")), money(m.get("price_out")), dl]
        elif key == "ctx":
            row = [rank_txt, name, org, w, ctx(m.get("context_length")), num(m.get("arena_score")), money(blended_price(m)), dl]
        else:
            row = [rank_txt, name, org, m.get("license") or "-", num(m.get("arena_score")), integer(m.get("arena_votes")), ctx(m.get("context_length")), dl]
        out.append("| " + " | ".join(str(c) for c in row) + " |")
    nl = chr(10)
    header = "# " + title + nl + nl + "> " + desc + nl + nl
    header += "> Snapshot: " + SNAPSHOT_DATE + " | " + str(len(rows)) + " models" + nl + nl
    return header + nl.join(out) + nl

def main():
    global SNAPSHOT_DATE
    ap = argparse.ArgumentParser()
    ap.add_argument("--api", default=API_DEFAULT)
    ap.add_argument("--out", default=".")
    ap.add_argument("--limit", type=int, default=50)
    ap.add_argument("--date", default="")
    args = ap.parse_args()
    data = fetch(args.api)
    models = data["models"]
    gen_at = data.get("generated_at") or datetime.now(timezone.utc).isoformat()
    date = args.date or datetime.now(timezone.utc).strftime("%Y-%m-%d")
    SNAPSHOT_DATE = date
    for m in models:
        for k in [k for k in list(m.keys()) if k.startswith("aa_")]:
            m.pop(k, None)
    out = args.out
    os.makedirs(os.path.join(out, "leaderboard"), exist_ok=True)
    os.makedirs(os.path.join(out, "data", "history"), exist_ok=True)
    prev_models = []
    latest = os.path.join(out, "data", "latest.json")
    if os.path.isfile(latest):
        try:
            prev_models = json.load(open(latest, encoding="utf-8")).get("models", [])
        except Exception:
            prev_models = []
    prev_ranks = {}
    for key, title, fn, desc in VIEWS:
        if key == "budget":
            continue  # 预算榜无排名涨跌概念
        rows, keyfn = fn(prev_models)
        rows = sort_rows(rows, key, keyfn)
        prev_ranks[key] = {m.get("id"): i for i, m in enumerate(rows, 1)}
    for key, title, fn, desc in VIEWS:
        with open(os.path.join(out, "leaderboard", key + ".md"), "w", encoding="utf-8") as f:
            f.write(render_view(key, title, fn, desc, models, prev_ranks, args.limit))
    for stale in ("intel.md", "coding.md", "speed.md", "cheap.md"):
        p = os.path.join(out, "leaderboard", stale)
        if os.path.isfile(p):
            os.remove(p)
    snapshot = {"generated_at": gen_at, "date": date,
                "schema_version": data.get("schema_version", 1),
                "sources": data.get("sources", {}), "count": len(models), "models": models}
    for p in (latest, os.path.join(out, "data", "history", date + ".json")):
        with open(p, "w", encoding="utf-8") as f:
            json.dump(snapshot, f, ensure_ascii=False, indent=1)
    print(json.dumps({"ok": True, "date": date, "models": len(models),
                      "views": [v[0] for v in VIEWS],
                      "sources": {k: (v.get("ok") if isinstance(v, dict) else v)
                                  for k, v in data.get("sources", {}).items()}}, ensure_ascii=False))

if __name__ == "__main__":
    main()
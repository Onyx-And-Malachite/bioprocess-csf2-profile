#!/usr/bin/env python3
"""
gap_report.py — Score a NIST CSF 2.0 Current vs. Target profile and a risk register.

What it does
  1. Validates profile/csf2-profile.yaml against schema/profile.schema.json
  2. Checks that every CSF reference in the risk register exists in the profile
  3. Calculates average current/target maturity and gap per CSF function
  4. Ranks risks (likelihood x impact) and subcategory gaps
  5. Writes reports/gap-report.md and reports/gap-chart.png

Usage
  python tools/gap_report.py            # validate + generate report
  python tools/gap_report.py --check    # validate only (used in CI)
  python tools/gap_report.py --summary FILE   # also append a short summary (used for
                                              # the GitHub Actions run page)
"""
import argparse
import csv
import json
import sys
from collections import defaultdict
from datetime import date
from pathlib import Path

import yaml
from jsonschema import ValidationError, validate

ROOT = Path(__file__).resolve().parent.parent
PROFILE = ROOT / "profile" / "csf2-profile.yaml"
SCHEMA = ROOT / "schema" / "profile.schema.json"
RISKS = ROOT / "risk-register" / "risks.csv"
OUT_DIR = ROOT / "reports"

FUNCTIONS = {
    "GV": "Govern", "ID": "Identify", "PR": "Protect",
    "DE": "Detect", "RS": "Respond", "RC": "Recover",
}


def load_profile():
    data = yaml.safe_load(PROFILE.read_text())
    schema = json.loads(SCHEMA.read_text())
    try:
        validate(instance=data, schema=schema)
    except ValidationError as e:
        sys.exit(f"[FAIL] Profile schema error: {e.message} at {list(e.path)}")

    errors = []
    seen = set()
    for s in data["subcategories"]:
        if s["id"] in seen:
            errors.append(f"Duplicate subcategory {s['id']}")
        seen.add(s["id"])
        if not s["id"].startswith(s["function"] + "."):
            errors.append(f"{s['id']} does not match function {s['function']}")
        if s["target"] < s["current"]:
            errors.append(f"{s['id']} target ({s['target']}) is below current ({s['current']})")
    if errors:
        sys.exit("[FAIL] " + "\n[FAIL] ".join(errors))
    return data


def load_risks(valid_ids):
    risks, errors = [], []
    with RISKS.open(newline="") as f:
        for row in csv.DictReader(f):
            row["likelihood"] = int(row["likelihood"])
            row["impact"] = int(row["impact"])
            for field in ("likelihood", "impact"):
                if not 1 <= row[field] <= 5:
                    errors.append(f"{row['risk_id']} {field} must be 1-5")
            row["score"] = row["likelihood"] * row["impact"]
            row["refs"] = [r.strip() for r in row["csf_refs"].split(";") if r.strip()]
            for ref in row["refs"]:
                if ref not in valid_ids:
                    errors.append(f"{row['risk_id']} references {ref}, which is not in the profile")
            risks.append(row)
    if errors:
        sys.exit("[FAIL] " + "\n[FAIL] ".join(errors))
    return risks


def rating(score):
    if score >= 20:
        return "Critical"
    if score >= 15:
        return "High"
    if score >= 8:
        return "Medium"
    return "Low"


def summarize(subcats):
    by_fn = defaultdict(list)
    for s in subcats:
        by_fn[s["function"]].append(s)
    summary = {}
    for fn in FUNCTIONS:
        items = by_fn.get(fn, [])
        if not items:
            continue
        cur = sum(i["current"] for i in items) / len(items)
        tgt = sum(i["target"] for i in items) / len(items)
        summary[fn] = {"count": len(items), "current": cur, "target": tgt, "gap": tgt - cur}
    return summary


def make_chart(summary, path):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    labels = [FUNCTIONS[f] for f in summary]
    cur = [summary[f]["current"] for f in summary]
    tgt = [summary[f]["target"] for f in summary]
    x = range(len(labels))
    w = 0.38

    fig, ax = plt.subplots(figsize=(9, 4.8), dpi=150)
    b1 = ax.bar([i - w / 2 for i in x], cur, w, label="Current", color="#9aa5b1")
    b2 = ax.bar([i + w / 2 for i in x], tgt, w, label="Target", color="#1f6f8b")
    ax.bar_label(b1, fmt="%.2f", fontsize=8)
    ax.bar_label(b2, fmt="%.2f", fontsize=8)
    ax.set_xticks(list(x), labels)
    ax.set_ylim(0, 4.5)
    ax.set_ylabel("Average maturity (1-4)")
    ax.set_title("NIST CSF 2.0 Current vs. Target — Downstream Purification Suite")
    ax.legend(frameon=False)
    ax.spines[["top", "right"]].set_visible(False)
    fig.tight_layout()
    fig.savefig(path)
    plt.close(fig)


def write_report(profile, summary, risks):
    subcats = profile["subcategories"]
    meta = profile["metadata"]
    risk_count = defaultdict(int)
    for r in risks:
        for ref in r["refs"]:
            risk_count[ref] += 1

    # Priority = maturity gap x number of linked risks (+1 so unlinked gaps still appear)
    ranked = sorted(
        subcats,
        key=lambda s: ((s["target"] - s["current"]) * (risk_count[s["id"]] + 1), s["target"] - s["current"]),
        reverse=True,
    )

    lines = [
        "# CSF 2.0 Gap Report",
        "",
        f"**Organization:** {meta['organization']}  ",
        f"**Scope:** {meta['scope']}  ",
        f"**Generated:** {date.today().isoformat()} by `tools/gap_report.py`",
        "",
        "![Current vs Target](gap-chart.png)",
        "",
        "## Summary by function",
        "",
        "| Function | Subcategories | Avg current | Avg target | Gap |",
        "|---|---|---|---|---|",
    ]
    for fn, s in summary.items():
        lines.append(f"| {FUNCTIONS[fn]} ({fn}) | {s['count']} | {s['current']:.2f} | {s['target']:.2f} | **{s['gap']:.2f}** |")

    lines += [
        "",
        "## Top 10 priority gaps",
        "",
        "Priority = (target - current) x (linked risks + 1).",
        "",
        "| Rank | ID | Current → Target | Linked risks | Owner | Gap to close |",
        "|---|---|---|---|---|---|",
    ]
    for i, s in enumerate(ranked[:10], 1):
        lines.append(f"| {i} | {s['id']} | {s['current']} → {s['target']} | {risk_count[s['id']]} | {s['owner']} | {s['gap']} |")

    lines += [
        "",
        "## Risk register (ranked)",
        "",
        "| ID | Asset | Scenario | L | I | Score | Rating | CSF refs |",
        "|---|---|---|---|---|---|---|---|",
    ]
    for r in sorted(risks, key=lambda r: r["score"], reverse=True):
        lines.append(
            f"| {r['risk_id']} | {r['asset']} | {r['threat_scenario']} | {r['likelihood']} | "
            f"{r['impact']} | {r['score']} | {rating(r['score'])} | {', '.join(r['refs'])} |"
        )

    lines += ["", "_Fictional data for portfolio purposes. Not an assessment of any real organization._", ""]
    (OUT_DIR / "gap-report.md").write_text("\n".join(lines))


def write_summary(summary, risks, subcats, path):
    """Short Markdown summary for the GitHub Actions run page ($GITHUB_STEP_SUMMARY)."""
    risk_count = defaultdict(int)
    for r in risks:
        for ref in r["refs"]:
            risk_count[ref] += 1
    ranked = sorted(
        subcats,
        key=lambda s: ((s["target"] - s["current"]) * (risk_count[s["id"]] + 1), s["target"] - s["current"]),
        reverse=True,
    )
    overall_cur = sum(s["current"] for s in subcats) / len(subcats)
    overall_tgt = sum(s["target"] for s in subcats) / len(subcats)
    lines = [
        "## CSF 2.0 Gap Report: Results",
        "",
        f"Overall maturity: **{overall_cur:.2f}** current vs **{overall_tgt:.2f}** target "
        f"(gap **{overall_tgt - overall_cur:.2f}**) across {len(subcats)} subcategories and {len(risks)} risks.",
        "",
        "### Gap by function",
        "| Function | Current | Target | Gap |",
        "|---|---|---|---|",
    ]
    for fn, s in summary.items():
        lines.append(f"| {FUNCTIONS[fn]} | {s['current']:.2f} | {s['target']:.2f} | **{s['gap']:.2f}** |")
    lines += ["", "### Top 5 priority gaps", "| Rank | ID | Current → Target | Linked risks | Gap to close |", "|---|---|---|---|---|"]
    for i, s in enumerate(ranked[:5], 1):
        lines.append(f"| {i} | {s['id']} | {s['current']} → {s['target']} | {risk_count[s['id']]} | {s['gap']} |")
    lines += ["", "### Top 5 risks", "| ID | Scenario | L × I | Score | Rating |", "|---|---|---|---|---|"]
    for r in sorted(risks, key=lambda r: r["score"], reverse=True)[:5]:
        lines.append(f"| {r['risk_id']} | {r['threat_scenario']} | {r['likelihood']} × {r['impact']} | {r['score']} | {rating(r['score'])} |")
    lines += ["", "Full report and chart: download the **csf2-gap-report** artifact below.", ""]
    with open(path, "a") as f:
        f.write("\n".join(lines))


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--check", action="store_true", help="validate inputs only")
    parser.add_argument("--summary", metavar="FILE", help="append a short Markdown summary to FILE")
    args = parser.parse_args()

    profile = load_profile()
    ids = {s["id"] for s in profile["subcategories"]}
    risks = load_risks(ids)
    print(f"[OK] Profile valid: {len(ids)} subcategories")
    print(f"[OK] Risk register valid: {len(risks)} risks, all CSF references resolve")
    if args.check:
        return

    OUT_DIR.mkdir(exist_ok=True)
    summary = summarize(profile["subcategories"])
    make_chart(summary, OUT_DIR / "gap-chart.png")
    write_report(profile, summary, risks)
    if args.summary:
        write_summary(summary, risks, profile["subcategories"], args.summary)
    print(f"[OK] Wrote {OUT_DIR / 'gap-report.md'} and gap-chart.png")


if __name__ == "__main__":
    main()

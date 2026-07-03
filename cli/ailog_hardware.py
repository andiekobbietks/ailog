#!/usr/bin/env python3
"""
ailog hardware recommend — given a budget, use case, and horizon,
output a vendor-neutral recommendation with TCO and AI-workload fit.

Usage:
    python ailog_hardware.py --budget 900 --use dev --years 5
    python ailog_hardware.py --interactive
"""
import argparse
import json
import sys
from datetime import datetime
from pathlib import Path

# 2026 vendor-neutral pricing snapshot, UK £ incl. VAT.
# Repairability scores from iFixit (10 = fully modular, 1 = glued).
# AI workload fit from `/ailog.dev/benchmarks/` baseline.
CATALOG = [
    {
        "id": "framework13-amd",
        "name": "Framework Laptop 13 (AMD Ryzen AI 9)",
        "vendor": "Framework",
        "url": "https://frame.work/products/laptop13-diy-amd-a9",
        "category": "laptop",
        "price_gbp": 1399,
        "tdp_w": 28,
        "npu_tops": 50,
        "ram_gb": 16,
        "ai_workload": "Phi-4-mini INT4 on NPU at ~40 tok/s, trains adapters in ~8h overnight at 23W battery",
        "repairability": 10,
        "best_for": ["dev", "right-to-repair"],
        "longevity_score": 9,
        "notes": "Modular ports, swappable mainboard, open firmware. The right-to-repair champion."
    },
    {
        "id": "macbook-air-15-m3",
        "name": "MacBook Air 15\" M3 (16GB)",
        "vendor": "Apple",
        "url": "https://apple.com/uk/shop/buy-mac/macbook-air",
        "category": "laptop",
        "price_gbp": 1499,
        "tdp_w": 22,
        "npu_tops": 0,
        "neural_engine_tops": 18,
        "ram_gb": 16,
        "ai_workload": "Unified memory → fine-tune Llama-3.2-3B in 45 min via MLX, 78 tok/s inference",
        "repairability": 4,
        "best_for": ["dev", "workstation"],
        "longevity_score": 7,
        "notes": "Solidered RAM, glued battery. Repairability 4/10. Long Apple silicon support is the trade."
    },
    {
        "id": "yoga-slim-7-snapdragon",
        "name": "Lenovo Yoga Slim 7 (Snapdragon X Elite)",
        "vendor": "Lenovo",
        "url": "https://www.currys.co.uk/s/search.html?query=lenovo+yoga+slim+7+snapdragon",
        "category": "laptop",
        "price_gbp": 899,
        "tdp_w": 28,
        "npu_tops": 45,
        "ram_gb": 16,
        "ai_workload": "NPU trains Phi-4-mini INT4 in ~8h, 42 tok/s inference at 23W battery",
        "repairability": 6,
        "best_for": ["dev", "edge"],
        "longevity_score": 7,
        "notes": "Cheapest proper Copilot+ PC. Microsoft NPU optimisation through Foundry Local."
    },
    {
        "id": "system76-lemur-pro",
        "name": "System76 Lemur Pro",
        "vendor": "System76",
        "url": "https://system76.com/laptops/lemur",
        "category": "laptop",
        "price_gbp": 1599,
        "tdp_w": 35,
        "npu_tops": 0,
        "ram_gb": 16,
        "ai_workload": "Linux-native, needs discrete GPU for serious training; otherwise CPU/NPU inference",
        "repairability": 8,
        "best_for": ["right-to-repair", "dev"],
        "longevity_score": 8,
        "notes": "Open firmware (coreboot), documentation, modular design. Linux-first."
    },
    {
        "id": "rpi5-aihat",
        "name": "Raspberry Pi 5 (8GB) + AI HAT+ 2",
        "vendor": "Raspberry Pi Foundation",
        "url": "https://thepihut.com/products/raspberry-pi-5",
        "category": "edge",
        "price_gbp": 95,
        "tdp_w": 8,
        "npu_tops": 0,
        "ram_gb": 8,
        "ai_workload": "Phi-3-mini INT4 at 2.3 tok/s; trains adapter in 3-5 days; perfect for true edge inference",
        "repairability": 10,
        "best_for": ["edge", "browser"],
        "longevity_score": 9,
        "notes": "£95 hardware, 7W idle. The edge of edge. Add a desktop as training rig and pair them."
    },
    {
        "id": "desktop-rtx3090-used",
        "name": "Custom desktop (RTX 3090 24GB, used)",
        "vendor": "Various (CeX, eBay, Scan refurb)",
        "url": "https://cex.uk/",
        "category": "desktop",
        "price_gbp": 800,
        "tdp_w": 350,
        "npu_tops": 0,
        "ram_gb": 32,
        "ai_workload": "Best $/AI perf. QLoRA on 7B in 30-45 min, 132 tok/s inference, runs any .ailog pipeline",
        "repairability": 10,
        "best_for": ["dev", "workstation"],
        "longevity_score": 9,
        "notes": "Used market gold. Modular PSU/RAM/GPU upgrade path. Repairability 10/10."
    },
    {
        "id": "desktop-rtx4090",
        "name": "Custom desktop (RTX 4090 24GB, new)",
        "vendor": "Scan, Box, Currys (gaming desks)",
        "url": "https://currys.co.uk/s/search.html?query=rtx+4090",
        "category": "desktop",
        "price_gbp": 2200,
        "tdp_w": 450,
        "npu_tops": 0,
        "ram_gb": 64,
        "ai_workload": "Fastest single-GPU training. 18 min QLoRA on 3B. 195 tok/s inference.",
        "repairability": 10,
        "best_for": ["workstation"],
        "longevity_score": 9,
        "notes": "Frontier performance at 2026 prices. Worth it only if .ailog work exceeds 4h/day."
    }
]

USE_LABELS = {
    "browser": "Browser + light local AI (<1B models)",
    "dev": "Dev / coding agent / fine-tuning (3-7B)",
    "edge": "Edge / battery-first",
    "workstation": "Workstation / multi-agent",
    "right-to-repair": "Right-to-repair / modular"
}

# UK average electricity: £0.34/kWh
ELECTRICITY_GBP_PER_KWH = 0.34
DUTY_CYCLE = 0.5  # real-world average for AI workloads

def compute_tco(item: dict, years: int) -> dict:
    """True cost of ownership incl. electricity + depreciation."""
    power_kwh_per_year = (item["tdp_w"] * 24 * 365 / 1000) * DUTY_CYCLE
    electricity_year = power_kwh_per_year * ELECTRICITY_GBP_PER_KWH
    electricity_total = electricity_year * years
    return {
        "purchase": item["price_gbp"],
        "electricity_year": round(electricity_year, 2),
        "electricity_total": round(electricity_total, 2),
        "tco_total": round(item["price_gbp"] + electricity_total, 2),
        "tco_per_year": round((item["price_gbp"] + electricity_total) / years, 2),
        "annual_residual_pct": [85, 70, 55, 40, 25, 15, 10][min(years - 1, 6)] if years >= 1 else None,
        "depreciated_value": round(item["price_gbp"] * [85, 70, 55, 40, 25, 15, 10][min(years - 1, 6)] / 100, 2) if years >= 1 else None
    }

def score_item(item: dict, budget: int, use: str, years: int) -> float:
    """Higher = better fit. Considers price, workload fit, repairability, longevity."""
    # base: in-budget?
    if item["price_gbp"] > budget * 1.5:
        return -100
    score = 0
    # workload fit
    if use in item["best_for"]:
        score += 30
    # repairability matters for longevity
    score += item["repairability"] * 2
    # AI capability (npu_tops + ram proxy)
    score += min(item.get("npu_tops", 0) / 5, 20)
    score += min(item["ram_gb"] / 2, 10)
    # price-distance penalty
    diff = abs(item["price_gbp"] - budget) / budget
    score -= diff * 30
    # longevity multiplier
    score *= (item["longevity_score"] / 7)
    return score

def recommend(budget: int, use: str, years: int, top_n: int = 3) -> list:
    scored = []
    for item in CATALOG:
        s = score_item(item, budget, use, years)
        tco = compute_tco(item, years)
        scored.append({"item": item, "score": round(s, 2), "tco": tco})
    scored.sort(key=lambda x: -x["score"])
    return scored[:top_n]

def format_table(recs: list) -> str:
    if not recs:
        return "No items match your criteria."
    lines = []
    lines.append(f"{'#':<3} {'Hardware':<38} {'£':>6} {'5yr TCO':>9} {'Repair':>7} {'AI fit':>8}")
    lines.append("─" * 75)
    for i, r in enumerate(recs, 1):
        item = r["item"]
        tco = r["tco"]
        lines.append(
            f"{i:<3} {item['name'][:36]:<38} "
            f"£{item['price_gbp']:>5} £{tco['tco_total']:>7} "
            f"{item['repairability']:>6}/10 "
            f"{'⭐'*min(5, item['repairability']//2):>8}"
        )
    return "\n".join(lines)

def format_recommendation(rec: dict, budget: int, use: str, years: int) -> str:
    item = rec["item"]
    tco = rec["tco"]
    cursor_equiv = 20 * 12 * years
    savings = cursor_equiv - tco["tco_total"]
    return (
        f"\n=== Hardware: {item['name']} ===\n"
        f"  Vendor: {item['vendor']}\n"
        f"  URL:    {item['url']}\n"
        f"  Price:  £{item['price_gbp']}\n"
        f"\n"
        f"  True cost of ownership ({years} years):\n"
        f"    Purchase:                  £{item['price_gbp']}\n"
        f"    Electricity (£{ELECTRICITY_GBP_PER_KWH}/kWh): £{tco['electricity_total']} over {years}y\n"
        f"    TCO total:                 £{tco['tco_total']}\n"
        f"    TCO per year:               £{tco['tco_per_year']}/yr\n"
        f"    Residual value at Y{years}:     £{tco['depreciated_value']} ({tco['annual_residual_pct']}%)\n"
        f"\n"
        f"  AI workload fit:\n"
        f"    {item['ai_workload']}\n"
        f"\n"
        f"  Repairability (iFixit): {item['repairability']}/10\n"
        f"  Longevity score:        {item['longevity_score']}/10\n"
        f"  Notes: {item['notes']}\n"
        f"\n"
        f"  Compare to Cursor subscription over same period:\n"
        f"    Cursor (£20/mo):          £{cursor_equiv}\n"
        f"    This hardware:             £{tco['tco_total']}\n"
        f"    Savings:                  £{savings} (£{savings / years:.0f}/year)\n"
    )

def main():
    ap = argparse.ArgumentParser(description="Vendor-neutral AI hardware advisor")
    ap.add_argument("--budget", type=int, help="GBP budget")
    ap.add_argument("--use", choices=list(USE_LABELS.keys()), help="Use case")
    ap.add_argument("--years", type=int, default=5, help="Keep it for N years")
    ap.add_argument("--interactive", action="store_true", help="Interactive mode")
    ap.add_argument("--json", action="store_true", help="JSON output")
    ap.add_argument("--save", help="Save to file (JSON)")
    args = ap.parse_args()

    if args.interactive or (not args.budget or not args.use):
        try:
            args.budget = int(input("Budget (£): ").strip() or "900")
            print("Use cases: dev, browser, edge, workstation, right-to-repair")
            args.use = input("Use case (default: dev): ").strip() or "dev"
            args.years = int(input("Years (default 5): ").strip() or "5")
        except (KeyboardInterrupt, EOFError):
            sys.exit(0)

    recs = recommend(args.budget, args.use, args.years)

    if args.json:
        out = [{"rec": r} for r in recs]
        s = json.dumps([{"rank": i + 1, **r} for i, r in enumerate(recs)], indent=2)
        if args.save:
            Path(args.save).write_text(s)
            print(f"Saved: {args.save}")
        else:
            print(s)
    else:
        print(f"\nRecommendation for: £{args.budget} budget / {USE_LABELS[args.use]} / keep {args.years} years\n")
        print(format_table(recs))
        print(format_recommendation(recs[0], args.budget, args.use, args.years))

if __name__ == "__main__":
    main()

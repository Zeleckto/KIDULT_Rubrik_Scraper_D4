"""
examples/score_all_products.py
================================
Ready-to-run example that scores all Smartivity products + 8 competitor
benchmarks using the debiased Kidult Rubric v2.0.

D1, D2, D3 are pre-filled from the April 2026 analysis report.
D4 is auto-fetched from Amazon when you run with --auto-d4.

Run:
    # With D4 pre-filled (no internet needed):
    python examples/score_all_products.py

    # With D4 auto-fetched from Amazon.com:
    python examples/score_all_products.py --auto-d4

    # Save results to CSV:
    python examples/score_all_products.py --output results.csv
"""

import sys
import argparse
import csv

sys.path.insert(0, ".")  # allow running from repo root

from kidult_rubric import ProductScore, score_products

# ============================================================
# SMARTIVITY PRODUCTS
# D1/D2/D3 from April 2026 analysis (Part B of scored doc).
# D4 pre-filled based on Amazon listing verification.
#
# D1 scoring (DEBIASED v2.0):
#   3 = >500 parts AND ≥3 mechanisms AND >3h
#   2 = 100-500 parts, 1-2 mechanisms, 60-180 min
#   1 = <100 parts OR <30 min
# ============================================================

SMARTIVITY_PRODUCTS = [
    # ── Collection A: Mechanical Marvels ───────────────────────
    ProductScore(
        product_name="Pinball Machine",
        asin="B08P5XGHJG", marketplace="com",
        d1=2,  # 143 parts ~90 min — below 500-part threshold → 2
        d2=3,  # 'building sets' = 61% adult self-purchase (Toy Assoc 2022)
        d3=3,  # kinetic, permanent, desk-scale — max display score
        d4=3,  # 'Ages 8-99' explicit adult label on Amazon listing
        collection="A: Mechanical Marvels",
        d1_notes="143 parts, ~90 min. Below 500-part threshold (D1=3 requires >500).",
        d2_notes="Building sets = 61% adult self-purchase (Toy Association 2022).",
        d3_notes="Kinetic pinball action, permanent wood structure, desk-scale.",
        d4_notes="'Ages 8-99' label confirmed on amazon.com/dp/B08P5XGHJG.",
    ),
    ProductScore(
        product_name="Foosball Table",
        asin="B09F9WL15V", marketplace="com",
        d1=2, d2=3, d3=3, d4=2,
        collection="A: Mechanical Marvels",
        d1_notes="Est. 100-200 parts, 60-90 min assembly.",
        d2_notes="Board/tabletop games = 65% adult self-purchase (Toy Association 2022).",
        d3_notes="Permanent tabletop game — display and play value.",
        d4_notes="No explicit 18+ label; adult-capable language in description.",
    ),
    ProductScore(
        product_name="Roller Coaster Marble Slide",
        asin="B07QQ1ZK4X", marketplace="com",
        d1=2, d2=2, d3=3, d4=2,
        collection="A: Mechanical Marvels",
        d1_notes="Est. 100-200 parts, 60-90 min.",
        d2_notes="Explorative toys +19% H1 2025 (Circana US).",
        d3_notes="Kinetic marble run — permanent kinetic display object.",
        d4_notes="Adult language in description; no explicit 18+ age label.",
    ),
    ProductScore(
        product_name="Robotic Mechanical Hand",
        asin="B09PD8KW9Z", marketplace="com",
        d1=2, d2=3, d3=3, d4=3,
        collection="A: Mechanical Marvels",
        d1_notes="Est. 150 parts, hydraulic + string mechanism, ~90 min.",
        d2_notes="Building sets (61%) — mechanical engineering kit category.",
        d3_notes="Striking kinetic display object; STEM identity signal on desk.",
        d4_notes="'Adults Welcome' language confirmed in product description.",
    ),
    ProductScore(
        product_name="Chain Reaction Engineering",
        asin=None, marketplace="com",
        d1=2, d2=3, d3=3, d4=2,
        collection="A: Mechanical Marvels",
        d1_notes="Est. 150-200 parts, chain-reaction sequencing, ~120 min.",
        d2_notes="Building sets (61%).",
        d3_notes="Chain-reaction machine = permanent kinetic desk sculpture.",
        d4_notes="No US ASIN confirmed; adult language on smartivity.in.",
    ),
    ProductScore(
        product_name="Joystick Arcade Maze",
        asin=None, marketplace="com",
        d1=2, d2=2, d3=2, d4=2,
        collection="A: Mechanical Marvels",
        d1_notes="Est. 100-150 parts, joystick mechanism.",
        d2_notes="Board/tabletop games alignment.",
        d3_notes="Playable display object — moderate display value.",
        d4_notes="Adult-capable description language.",
    ),
    ProductScore(
        product_name="Mini Pinball (Handheld)",
        asin="B09F9SR3LM", marketplace="com",
        d1=1, d2=2, d3=2, d4=1,
        collection="A: Mechanical Marvels",
        d1_notes="< 100 parts, < 30 min assembly — D1=1.",
        d2_notes="Toy / explorative secondary match.",
        d3_notes="Small but cute display object — moderate.",
        d4_notes="No adult label; primarily child-positioned on listing.",
    ),
    ProductScore(
        product_name="Polar Puck Magnetic Hockey",
        asin=None, marketplace="com",
        d1=1, d2=2, d3=2, d4=1,
        collection="A: Mechanical Marvels",
        d1_notes="< 50 parts estimated.",
        d2_notes="Tabletop game alignment.",
        d3_notes="Functional display game.",
        d4_notes="No confirmed adult label.",
    ),

    # ── Collection B: Engineering Kits ─────────────────────────
    ProductScore(
        product_name="Multi-Build Hydraulic Kit (25-in-1)",
        asin=None, marketplace="com",
        d1=2, d2=3, d3=2, d4=2,
        collection="B: Engineering",
        d1_notes="Multiple build configurations, hydraulic mechanism, ~120 min.",
        d2_notes="Building sets (61%) direct match.",
        d3_notes="Assembled hydraulic machine — moderate display (non-kinetic at rest).",
        d4_notes="Adult-capable description; no explicit label confirmed.",
    ),
    ProductScore(
        product_name="Clash of Cyborgs (STEAM Warriors)",
        asin=None, marketplace="com",
        d1=2, d2=3, d3=2, d4=2,
        collection="B: Engineering",
        d1_notes="Est. 150-200 parts, dual-build battle mechanism.",
        d2_notes="Building sets (61%).",
        d3_notes="Display-capable assembled robot.",
        d4_notes="No confirmed adult Amazon label.",
    ),
    ProductScore(
        product_name="Hydraulic Plane Launcher",
        asin=None, marketplace="com",
        d1=2, d2=2, d3=1, d4=1,
        collection="B: Engineering",
        d1_notes="Hydraulic mechanism, 60-90 min.",
        d2_notes="Explorative secondary match.",
        d3_notes="No meaningful permanent display (projectile toy).",
        d4_notes="Child-facing listing language.",
    ),
    ProductScore(
        product_name="Speedster Racing Car",
        asin=None, marketplace="com",
        d1=2, d2=2, d3=2, d4=1,
        collection="B: Engineering",
        d1_notes="Gear-and-spring mechanism, ~60 min.",
        d2_notes="Vehicles — secondary adult match (die-cast/vehicles 40%).",
        d3_notes="Built vehicle has moderate display value.",
        d4_notes="No confirmed adult label.",
    ),
    ProductScore(
        product_name="Rocket Launcher Kit",
        asin=None, marketplace="com",
        d1=1, d2=2, d3=1, d4=1,
        collection="B: Engineering",
        d1_notes="Simple mechanism, < 60 min.",
        d2_notes="Explorative secondary.",
        d3_notes="No permanent display output.",
        d4_notes="Child-facing on listing.",
    ),
    ProductScore(
        product_name="Military Missile Truck",
        asin=None, marketplace="com",
        d1=1, d2=2, d3=1, d4=1,
        collection="B: Engineering",
        d1_notes="Simple pull-back mechanism.",
        d2_notes="Vehicles secondary match.",
        d3_notes="No display value.",
        d4_notes="Child-facing.",
    ),

    # ── Collection C: Desk & Lifestyle ─────────────────────────
    ProductScore(
        product_name="Infinity Calendar & Desk Organiser",
        asin=None, marketplace="com",
        d1=2, d2=2, d3=3, d4=2,
        collection="C: Desk & Lifestyle",
        d1_notes="Est. 100-150 parts, rotating mechanism.",
        d2_notes="Building sets secondary/desk accessory.",
        d3_notes="Permanent desk object with functional display — max D3 for this type.",
        d4_notes="'Desk organiser' language — adult context clear.",
    ),
    ProductScore(
        product_name="Globe Trotters (3D Globe)",
        asin=None, marketplace="com",
        d1=2, d2=2, d3=3, d4=2,
        collection="C: Desk & Lifestyle",
        d1_notes="Est. 100-150 parts.",
        d2_notes="Building sets secondary.",
        d3_notes="Globe = permanent desk display object.",
        d4_notes="Adult-suitable desk object language.",
    ),
    ProductScore(
        product_name="Xylofun Music Machine",
        asin=None, marketplace="com",
        d1=2, d2=2, d3=2, d4=2,
        collection="C: Desk & Lifestyle",
        d1_notes="Mechanical music mechanism.",
        d2_notes="Explorative/craft secondary.",
        d3_notes="Moderate display — music machine is interesting but not visual art.",
        d4_notes="Adult gift language in description.",
    ),
    ProductScore(
        product_name="Pirate's Telescope",
        asin=None, marketplace="com",
        d1=1, d2=1, d3=2, d4=1,
        collection="C: Desk & Lifestyle",
        d1_notes="Simple assembly, < 50 parts.",
        d2_notes="No strong adult survey category match.",
        d3_notes="Assembled telescope has moderate display value.",
        d4_notes="No adult label; child-facing positioning.",
    ),

    # ── Collection D: Science Kits ──────────────────────────────
    ProductScore(
        product_name="Mega Science Kit (150+ experiments)",
        asin=None, marketplace="com",
        d1=2, d2=3, d3=1, d4=1,
        collection="D: Science Kits",
        d1_notes="Multiple experiments = extended activity time.",
        d2_notes="Arts/crafts/activity = building sets adjacent (61%).",
        d3_notes="Consumable experiments — no permanent display object. D3=1.",
        d4_notes="No adult label; presented as children's educational toy.",
    ),
    ProductScore(
        product_name="Chemistry Experiments Kit",
        asin=None, marketplace="com",
        d1=2, d2=3, d3=1, d4=1,
        collection="D: Science Kits",
        d1_notes="Multi-step chemistry experiments.",
        d2_notes="Arts/crafts/science activity match.",
        d3_notes="Consumable — no permanent display output.",
        d4_notes="No adult label.",
    ),
    ProductScore(
        product_name="Mega Crystal Earth Science Kit",
        asin=None, marketplace="com",
        d1=2, d2=2, d3=2, d4=1,
        collection="D: Science Kits",
        d1_notes="Crystal growing requires days of patient observation.",
        d2_notes="Science activity secondary.",
        d3_notes="Grown crystals ARE a permanent display object — exception in science range. D3=2.",
        d4_notes="No adult label confirmed.",
    ),
    ProductScore(
        product_name="Electro PlayLab",
        asin=None, marketplace="com",
        d1=2, d2=3, d3=1, d4=1,
        collection="D: Science Kits",
        d1_notes="Electronics circuit experiments.",
        d2_notes="Building/STEM activity match.",
        d3_notes="Consumable activity kit.",
        d4_notes="No adult label.",
    ),
    ProductScore(
        product_name="Human Body (5-in-1 DIY)",
        asin=None, marketplace="com",
        d1=1, d2=2, d3=1, d4=1,
        collection="D: Science Kits",
        d1_notes="Simple anatomy model.",
        d2_notes="Educational activity.",
        d3_notes="No display value.",
        d4_notes="Child-facing.",
    ),
    ProductScore(
        product_name="Path Maker (Coding Toy)",
        asin=None, marketplace="com",
        d1=1, d2=2, d3=1, d4=1,
        collection="D: Science Kits",
        d1_notes="Coding cards — no physical assembly.",
        d2_notes="Educational toy.",
        d3_notes="No display value.",
        d4_notes="Child-facing.",
    ),
]

# ============================================================
# COMPETITOR BENCHMARKS (Part G)
# ============================================================

COMPETITOR_PRODUCTS = [
    ProductScore(
        product_name="LEGO Icons Eiffel Tower",
        asin="B0BMQJXNQ7", marketplace="com",
        d1=3,  # 10,001 parts, ~25 hours — meets all D1=3 criteria
        d2=3, d3=3, d4=3,
        collection="BENCHMARK: Build Kit",
        d1_notes="10,001 parts, 4-section build, ~25 hours documented.",
        d4_notes="Explicit '18+' label; 'Adults Welcome' on LEGO.com.",
    ),
    ProductScore(
        product_name="LEGO Botanicals Bonsai Tree",
        asin="B08F5GXS9Z", marketplace="com",
        d1=2, d2=3, d3=3, d4=3,
        collection="BENCHMARK: Build Kit",
        d1_notes="878 parts, ~4 hours — above 500-part threshold is borderline; scored 2.",
        d4_notes="Labeled '18+'; 'mindful activity', 'home decor' language.",
    ),
    ProductScore(
        product_name="Ugears Tractor",
        asin="B075Y52B6P", marketplace="com",
        d1=2, d2=3, d3=3, d4=3,
        collection="BENCHMARK: Build Kit",
        d1_notes="300-400 parts, ~3-5 hours — below 500 threshold → D1=2.",
        d4_notes="'Adult Craft' in title; reviews: '69-year-old engineer'.",
    ),
    ProductScore(
        product_name="ROKR Tower Coaster",
        asin="B07HDK244K", marketplace="com",
        d1=3,  # 294 parts BUT 6 hours documented — time criterion alone = D1=3
        d2=3, d3=3, d4=2,
        collection="BENCHMARK: Build Kit",
        d1_notes="294 parts but '6 hours to build' documented — time criterion = D1=3.",
        d4_notes="'for adults' in title; no explicit 18+ label → D4=2.",
    ),
    ProductScore(
        product_name="Thames & Kosmos Pinball Machine Maker",
        asin="B07DPVMKNM", marketplace="com",
        d1=2, d2=3, d3=3, d4=2,
        collection="BENCHMARK: Build Kit",
        d1_notes="~130 parts, 2-3 hours.",
        d4_notes="'Ages 8+'; primarily child-positioned. D4=2 for adult-capable language.",
    ),
    ProductScore(
        product_name="Funko Pop Spider-Man",
        asin="B00RWF85NM", marketplace="com",
        d1=1, d2=2, d3=3, d4=3,
        collection="BENCHMARK: Collectible",
        d1_notes="No assembly — D1=1.",
        d4_notes="Reviews: 'collector', 'my shelf', 'for myself' → D4=3.",
    ),
    ProductScore(
        product_name="Squishmallow (large plush)",
        asin="B07GX3NZSW", marketplace="com",
        d1=1, d2=2, d3=2, d4=3,
        collection="BENCHMARK: Wellness/Plush",
        d1_notes="No assembly.",
        d4_notes="Reviews: 'stress relief', 'for myself', 'bought 6' → D4=3.",
    ),
    ProductScore(
        product_name="Ravensburger 1000pc Puzzle",
        asin="B0CMXTNBBV", marketplace="com",
        d1=3, d2=2, d3=1, d4=3,
        collection="BENCHMARK: Puzzle",
        d1_notes="1,000 pieces, 3-8+ hours — meets D1=3 time criterion.",
        d3_notes="Completed puzzle rarely permanently displayed → D3=1.",
        d4_notes="'adult puzzle', 'for me', 'stress relief' → D4=3.",
    ),
    ProductScore(
        product_name="Magic: The Gathering Booster",
        asin="B09PBSNM5Y", marketplace="com",
        d1=1, d2=2, d3=2, d4=3,
        collection="BENCHMARK: Trading Card",
        d1_notes="No assembly.",
        d3_notes="Cards displayable in binder/sleeves — D3=2.",
        d4_notes="Reviews: 'tournament', 'my husband', 'collector' → D4=3.",
    ),
    ProductScore(
        product_name="Play-Doh Classic [CONTROL — should score LOW]",
        asin="B073QZJZ6K", marketplace="com",
        d1=1, d2=1, d3=1, d4=1,
        collection="CONTROL",
        d1_notes="No meaningful assembly.",
        d2_notes="No adult self-purchase survey match.",
        d3_notes="No permanent display output.",
        d4_notes="'Ages 2+'; reviews exclusively mention toddlers.",
    ),
]


def print_table(products: list[ProductScore]) -> None:
    print(f"\n{'Product':<35} {'Coll.':<22} {'D1':>3} {'D2':>3} {'D3':>3} "
          f"{'D4':>3} {'Tot':>4} {'Band':<6}")
    print("─" * 95)
    current_coll = None
    for p in products:
        if p.collection != current_coll:
            current_coll = p.collection
            print(f"\n  {current_coll}")
        star = "★" if p.total >= 10 else "  "
        print(f"  {star} {p.product_name:<32} {'':<22} "
              f"{p.d1:>3} {p.d2:>3} {p.d3:>3} {p.d4:>3} "
              f"{p.total:>4}   {p.band}")


def main():
    parser = argparse.ArgumentParser(
        description="Score all Smartivity + competitor products with Kidult Rubric v2.0"
    )
    parser.add_argument("--auto-d4", action="store_true",
                        help="Fetch D4 scores from Amazon (needs internet)")
    parser.add_argument("--output", default=None,
                        help="Save results to CSV file")
    parser.add_argument("--competitors-only", action="store_true",
                        help="Only score benchmark products")
    args = parser.parse_args()

    all_products = ([] if args.competitors_only else SMARTIVITY_PRODUCTS) + COMPETITOR_PRODUCTS
    results = score_products(all_products, auto_d4=args.auto_d4)

    # Separate back out for display
    smartivity = [p for p in results if "BENCHMARK" not in p.collection and "CONTROL" not in p.collection]
    benchmarks  = [p for p in results if "BENCHMARK" in p.collection or "CONTROL" in p.collection]

    if not args.competitors_only:
        print("\n" + "="*95)
        print("  SMARTIVITY PRODUCTS — Kidult Rubric v2.0 (Debiased)")
        print("="*95)
        print_table(sorted(smartivity, key=lambda p: (p.collection, -p.total)))

    print("\n" + "="*95)
    print("  BENCHMARK PRODUCTS — Validation Check")
    print("="*95)
    print_table(sorted(benchmarks, key=lambda p: (-p.total, p.collection)))

    print(f"\n\n  Top 5 Smartivity adult-priority products:")
    for i, p in enumerate(sorted(smartivity, key=lambda p: -p.total)[:5], 1):
        print(f"  {i}. {p.product_name:<35} {p.total}/12  {p.band}")

    if args.output:
        fieldnames = list(results[0].to_dict().keys())
        with open(args.output, "w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=fieldnames)
            writer.writeheader()
            for p in results:
                writer.writerow(p.to_dict())
        print(f"\n  Results saved to {args.output}")


if __name__ == "__main__":
    main()

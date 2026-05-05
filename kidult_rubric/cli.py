"""
kidult_rubric.cli
=================
Command-line interface for the Kidult Rubric Scorer.

Usage examples
--------------
Score a single ASIN:
    kidult-score --asin B08P5XGHJG --d1 2 --d2 3 --d3 3 --name "Smartivity Pinball"

Score from CSV (with --auto-d4 to fetch D4 from Amazon):
    kidult-score --csv products.csv --output results.csv --auto-d4

Print score without fetching Amazon:
    kidult-score --asin B08P5XGHJG --d1 2 --d2 3 --d3 3 --d4 3 --name "Pinball"

CSV format (see examples/products_template.csv for a template):
    product_name, asin, marketplace, d1, d2, d3, d4, collection
"""

import argparse
import csv
import json
import sys
import logging

from .scorer import ProductScore, score_products

logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")


def _print_result(p: ProductScore, fmt: str = "table") -> None:
    if fmt == "json":
        print(json.dumps(p.to_dict(), indent=2))
        return

    bar = "█" * p.total + "░" * (12 - p.total)
    band_colors = {"HIGH": "\033[92m", "MED+": "\033[96m",
                   "MED": "\033[93m", "LOW": "\033[91m"}
    reset = "\033[0m"
    color = band_colors.get(p.band, "")
    print(f"\n{'─'*54}")
    print(f"  {p.product_name}")
    print(f"  ASIN       : {p.asin or '—'} ({p.marketplace})")
    print(f"  D1 Flow    : {p.d1}/3  {p.d1_notes[:50] if p.d1_notes else ''}")
    print(f"  D2 Survey  : {p.d2}/3  {p.d2_notes[:50] if p.d2_notes else ''}")
    print(f"  D3 Display : {p.d3}/3  {p.d3_notes[:50] if p.d3_notes else ''}")
    print(f"  D4 Signal  : {p.d4}/3  "
          f"(ratio={p.adult_ratio}, label={p.age_label_found})")
    print(f"  Total      : {p.total}/12  {bar}")
    print(f"  Band       : {color}{p.band}{reset}")
    if p.d4_source_url:
        print(f"  Source     : {p.d4_source_url}")
    print(f"{'─'*54}")


def _load_csv(path: str) -> list[ProductScore]:
    products = []
    with open(path, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            p = ProductScore(
                product_name = row.get("product_name", "Unknown"),
                asin         = row.get("asin", "").strip() or None,
                marketplace  = row.get("marketplace", "com").strip() or "com",
                d1           = int(row.get("d1", 0)),
                d2           = int(row.get("d2", 0)),
                d3           = int(row.get("d3", 0)),
                d4           = int(row.get("d4", 0)),
                collection   = row.get("collection", "").strip(),
                d1_notes     = row.get("d1_notes", ""),
                d2_notes     = row.get("d2_notes", ""),
                d3_notes     = row.get("d3_notes", ""),
            )
            products.append(p)
    return products


def _save_csv(products: list[ProductScore], path: str) -> None:
    if not products:
        return
    fieldnames = list(products[0].to_dict().keys())
    with open(path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        for p in products:
            writer.writerow(p.to_dict())
    print(f"\nResults saved to {path}")


def main() -> None:
    parser = argparse.ArgumentParser(
        prog="kidult-score",
        description=(
            "Score a toy product on the Smartivity Kidult Rubric (v2.0). "
            "Each product is scored on D1 (Assembly Complexity), "
            "D2 (Adult Survey Match), D3 (Display Value), and "
            "D4 (Verified Adult Purchase Signal from Amazon). "
            "Total 4–12 maps to HIGH / MED+ / MED / LOW."
        ),
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )

    # Single-product mode
    single = parser.add_argument_group("Single product")
    single.add_argument("--name",  default="Product", help="Product name")
    single.add_argument("--asin",  default=None,      help="Amazon ASIN (10 chars)")
    single.add_argument("--marketplace", default="com",
                        choices=["com","co.uk","in","de","ca","com.au"],
                        help="Amazon marketplace (default: com)")
    single.add_argument("--d1", type=int, default=0, choices=[0,1,2,3],
                        help="D1: Assembly Complexity (1–3)")
    single.add_argument("--d2", type=int, default=0, choices=[0,1,2,3],
                        help="D2: Adult Survey Category Match (1–3)")
    single.add_argument("--d3", type=int, default=0, choices=[0,1,2,3],
                        help="D3: Display & Social Currency Value (1–3)")
    single.add_argument("--d4", type=int, default=0, choices=[0,1,2,3],
                        help="D4: Adult Purchase Signal (1–3). Omit to auto-fetch.")

    # Batch CSV mode
    batch = parser.add_argument_group("Batch CSV mode")
    batch.add_argument("--csv",    default=None, help="Input CSV path")
    batch.add_argument("--output", default=None, help="Output CSV path (optional)")

    # Options
    opts = parser.add_argument_group("Options")
    opts.add_argument("--auto-d4", action="store_true",
                      help="Fetch D4 score from Amazon (requires internet)")
    opts.add_argument("--delay", type=float, default=2.5,
                      help="Seconds between Amazon requests (default: 2.5)")
    opts.add_argument("--format", default="table", choices=["table","json"],
                      help="Output format (default: table)")

    args = parser.parse_args()

    # ── Batch mode ──────────────────────────────────────────────
    if args.csv:
        products = _load_csv(args.csv)
        print(f"Loaded {len(products)} products from {args.csv}")
        results = score_products(products, auto_d4=args.auto_d4, delay=args.delay)
        for p in results:
            _print_result(p, fmt=args.format)
        if args.output:
            _save_csv(results, args.output)
        return

    # ── Single-product mode ─────────────────────────────────────
    if args.d1 == 0 and not args.auto_d4:
        parser.print_help()
        print(
            "\nError: supply --d1, --d2, --d3 (and optionally --d4) for a single product, "
            "or use --csv for batch mode.",
            file=sys.stderr,
        )
        sys.exit(1)

    product = ProductScore(
        product_name=args.name,
        asin=args.asin,
        marketplace=args.marketplace,
        d1=args.d1, d2=args.d2, d3=args.d3, d4=args.d4,
    )

    results = score_products([product], auto_d4=args.auto_d4 and args.d4 == 0,
                             delay=args.delay)
    _print_result(results[0], fmt=args.format)


if __name__ == "__main__":
    main()

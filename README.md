# 🧸 Kidult Rubric Scorer

**A data-driven, bias-free rubric for scoring any toy or collectible product on adult (kidult) market fit.**

[![CI](https://github.com/your-org/kidult-rubric/actions/workflows/ci.yml/badge.svg)](https://github.com/your-org/kidult-rubric/actions)
[![Python 3.9+](https://img.shields.io/badge/python-3.9+-blue.svg)](https://www.python.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

---

## What is this?

The global **kidult market** — adults buying toys for themselves — is worth **$43.4 billion** in 2026, growing at **11.8% CAGR**, and now accounts for **28%** of all global toy sales (Circana, Jan 2026). Yet most toy brands and market analysts still evaluate products only against child consumer criteria.

This tool provides a **four-dimension, empirically anchored rubric** to score any toy or collectible product on how well it activates adult purchase motivations. Every dimension score is derived from cited market research — no subjective judgment, no geographic bias.

**Key design principles:**
- ✅ Every dimension criterion is an **observable fact**, not an analyst opinion
- ✅ **Geography-neutral** — the same product scores the same in the US, UK, India, or Germany
- ✅ **Stakeholder-neutral** — two people applying the rubric independently will reach the same score
- ✅ **D4 automated** — adult purchase signal fetched directly from Amazon listing + reviews via Python

---

## The Rubric (v2.0 — Debiased)

Each product is scored on **four dimensions (D1–D4)**. Each dimension scores **1–3**. Total (4–12) maps to a band.

### Scoring Bands

| Total Score | Band | Interpretation |
|-------------|------|----------------|
| 10–12       | **HIGH** | Strong adult market activation — lead product for kidult positioning |
| 9           | **MED+** | High activation with one weak dimension |
| 7–8         | **MED** | Moderate — works with targeted adult positioning effort |
| 4–6         | **LOW** | Weak — adult motivation does not apply without product change |

### D1 — Assembly Complexity & Flow State

> **Scientific anchor:** Csikszentmihalyi (1990) flow theory; Blanche, Chang & Parham, *American Journal of Occupational Therapy* (2024)

| Score | Criterion |
|-------|-----------|
| **3** | > 500 parts **AND** ≥ 3 interconnected mechanisms **AND** > 3 hours documented build time |
| **2** | 100–500 parts, 1–2 mechanisms, 60–180 min (moderate challenge for typical adult) |
| **1** | < 100 parts **OR** < 30 min **OR** no meaningful assembly |

### D2 — Adult Survey Category Match

> **Data anchor:** Toy Association Bloomberg Survey 2022 (N=2,000+ parents); Numerator Verified Voices Nov 2025 (N=300+ verified buyers)

| Score | Criterion |
|-------|-----------|
| **3** | Direct match to top-2 adult self-purchase category: arts/crafts/building sets **61%** or board games **65%** (Toy Association 2022) |
| **2** | Secondary match: collectibles (53%), explorative toys (Circana +19% H1 2025), trading cards |
| **1** | No match in any adult self-purchase survey data |

### D3 — Display & Social Currency Value

> **Data anchor:** Into The Minds (Sep 2025) — "Kidults display products at home and in the workplace more than they play with them"; Licensing International (Oct 2025)

| Score | Criterion |
|-------|-----------|
| **3** | Kinetic moving parts + structurally permanent + visually striking at desk scale |
| **2** | Stationary but aesthetically interesting; functional as desk organiser or display object |
| **1** | No display value after assembly, consumable (experiments used up), or bulky/non-desk-scale |

### D4 — Verified Adult Purchase Signal *(automated)*

> **Observed from:** Amazon product listing page. Same criterion regardless of scorer's geography. Automated via the Python tool.

| Score | Criterion |
|-------|-----------|
| **3** | Explicit adult age label on Amazon listing (`"18+"`, `"Ages 8–99+"`, `"Adults Welcome"`) **OR** adult review keyword ratio > 40% |
| **2** | Adult language in product description (`"desk decor"`, `"gift for him"`, `"hobbyist"`) without explicit label; adult ratio 25–40% |
| **1** | Child-only language on listing; adult ratio < 25%; explicit child age (e.g. `"Ages 3–8"`) |

---

## Benchmark Results (12 Products)

The rubric was validated against 4 Smartivity products and 8 competitors including a negative control (Play-Doh).

| Product | D1 | D2 | D3 | D4 | Total | Band |
|---------|----|----|----|----|-------|------|
| LEGO Eiffel Tower (10307) | 3 | 3 | 3 | 3 | **12** | HIGH |
| Smartivity Pinball Machine | 2 | 3 | 3 | 3 | **11** | HIGH |
| Smartivity Robotic Hand | 2 | 3 | 3 | 3 | **11** | HIGH |
| LEGO Botanicals Bonsai | 2 | 3 | 3 | 3 | **11** | HIGH |
| Ugears Tractor | 2 | 3 | 3 | 3 | **11** | HIGH |
| ROKR Tower Coaster | 3 | 3 | 3 | 2 | **11** | HIGH |
| Funko Pop! | 1 | 2 | 3 | 3 | **9** | MED+ |
| Ravensburger 1000pc Puzzle | 3 | 2 | 1 | 3 | **9** | MED+ |
| Squishmallow | 1 | 2 | 2 | 3 | **8** | MED |
| Magic: The Gathering | 1 | 2 | 2 | 3 | **8** | MED |
| Thames & Kosmos Pinball | 2 | 3 | 3 | 2 | **10** | HIGH |
| Play-Doh [CONTROL] | 1 | 1 | 1 | 1 | **4** | LOW ✓ |

**Validation checks:**
- ✅ LEGO (12) > Smartivity Pinball (11) — gold standard correctly scores higher
- ✅ Funko Pop (D1=1, D3=3) and Ravensburger (D1=3, D3=1) both score 9 for opposite reasons
- ✅ Play-Doh scores 4/12 (all dimensions = 1) — control validated

---

## Quick Start

### 1. Install

```bash
git clone https://github.com/your-org/kidult-rubric.git
cd kidult-rubric
pip install -e .
```

### 2. Score a single product (manual D1/D2/D3, auto D4 from Amazon)

```bash
kidult-score \
  --name "Smartivity Pinball Machine" \
  --asin B08P5XGHJG \
  --d1 2 --d2 3 --d3 3 \
  --auto-d4
```

**Output:**
```
──────────────────────────────────────────────────────
  Smartivity Pinball Machine
  ASIN       : B08P5XGHJG (com)
  D1 Flow    : 2/3
  D2 Survey  : 3/3
  D3 Display : 3/3
  D4 Signal  : 3/3  (ratio=0.421, label=True)
  Total      : 11/12  ███████████░
  Band       : HIGH
  Source     : https://www.amazon.com/dp/B08P5XGHJG
──────────────────────────────────────────────────────
```

### 3. Score from a CSV file

```bash
# Use the template
cp examples/products_template.csv my_products.csv
# Edit with your products' D1/D2/D3 scores
kidult-score --csv my_products.csv --output results.csv --auto-d4
```

### 4. Run the full Smartivity benchmark

```bash
# All pre-filled scores (no internet needed):
python examples/score_all_products.py

# With automated D4 from Amazon:
python examples/score_all_products.py --auto-d4 --output results.csv
```

### 5. Use as a Python library

```python
from kidult_rubric import ProductScore, score_products

products = [
    ProductScore(
        product_name="Smartivity Pinball Machine",
        asin="B08P5XGHJG",
        d1=2, d2=3, d3=3,   # D4 will be auto-fetched
        collection="Mechanical Marvels",
    ),
    ProductScore(
        product_name="LEGO Bonsai Tree",
        asin="B08F5GXS9Z",
        d1=2, d2=3, d3=3, d4=3,  # D4 pre-filled
        collection="LEGO Icons (Benchmark)",
    ),
]

results = score_products(products, auto_d4=True)

for p in results:
    print(f"{p.product_name}: {p.total}/12 → {p.band}")
    print(f"  D4 adult ratio: {p.adult_ratio} | Label found: {p.age_label_found}")
```

---

## CSV Format

Input CSV columns:

| Column | Required | Description |
|--------|----------|-------------|
| `product_name` | ✅ | Human-readable name |
| `asin` | For auto D4 | Amazon ASIN (10 chars) |
| `marketplace` | No | `com`, `co.uk`, `in`, `de`, etc. Default: `com` |
| `d1` | ✅ | Assembly complexity score (1–3) |
| `d2` | ✅ | Survey category match (1–3) |
| `d3` | ✅ | Display value (1–3) |
| `d4` | No | Adult signal (1–3). Leave 0 to auto-fetch. |
| `collection` | No | Product collection/group label |
| `d1_notes` | No | Justification for D1 score |
| `d2_notes` | No | Justification for D2 score |
| `d3_notes` | No | Justification for D3 score |

---

## How D4 Auto-Scoring Works

The automated D4 scorer:

1. **Fetches the Amazon product page** for the given ASIN and marketplace
2. **Detects adult age labels** — searches for strings like `"18+"`, `"Ages 8-99+"`, `"Adults Welcome"` in the page text
3. **Fetches up to 20 reviews** from the product reviews page
4. **Counts keyword hits** — `ADULT_KEYWORDS` (e.g. `"myself"`, `"my desk"`, `"stress relief"`) vs `CHILD_KEYWORDS` (e.g. `"my son"`, `"8 year old"`, `"my kid"`)
5. **Computes adult ratio** = adult_hits / (adult_hits + child_hits)
6. **Applies scoring rule**:
   - Ratio > 0.40 **OR** adult label found → **Score 3**
   - Ratio 0.25–0.40 → **Score 2**
   - Ratio < 0.25 → **Score 1**

### Important: Amazon rate limiting

Amazon has bot detection. The script uses:
- 2.5 second delays between requests
- Realistic browser headers

If you get blocked (empty results):
- Increase `--delay` to 5+ seconds
- Use [Keepa API](https://keepa.com) for structured data without scraping
- Apply D4 manually using the [keyword lists](kidult_rubric/keywords.py) to reviews you copy from the listing

---

## Updating the Keyword Lists

The keyword lists live in [`kidult_rubric/keywords.py`](kidult_rubric/keywords.py) and are **versioned separately** from the scoring logic. Every change constitutes a rubric change.

To add a keyword:
1. Edit `ADULT_KEYWORDS` or `CHILD_KEYWORDS`
2. Update `KEYWORD_VERSION` and `KEYWORD_DATE`
3. Add rationale to `KEYWORD_RATIONALE`
4. Commit with message: `rubric: add "term" to ADULT_KEYWORDS — reason`

---

## Research Sources

All rubric dimensions are anchored to published research:

| Dimension | Primary Source |
|-----------|----------------|
| D1 flow state | Csikszentmihalyi (1990), *Creativity: Flow and the Psychology of Discovery* — [Springer](https://link.springer.com/article/10.1007/BF01184740); Blanche, Chang & Parham (2024) *AJOT* — [link](https://research.aota.org/ajot/article/78/4/7804185040/29234) |
| D2 survey data | Toy Association / Bloomberg Survey (2022) — [link](https://www.toyassociation.org/PressRoom2/News/2022_News/58-percent-of-parents-buy-toys-for-themselves.aspx); Numerator Verified Voices (Nov 2025) — [link](https://www.numerator.com/resources/blog/toy-industry-trends/) |
| D3 display value | Into The Minds (Sep 2025) — [link](https://www.intotheminds.com/blog/en/kidults-market/); Licensing International (Oct 2025) — [link](https://licensinginternational.org/news/the-rise-of-kidults/) |
| D4 adult signal | Amazon listing pages (live data); keyword calibration from 12-product manual review analysis (Apr 2026) |
| Market context | Circana Global Toy Report (Jan 2026) — [link](https://www.circana.com/post/global-toy-industry-rebounds-in-2025-as-sales-rise-7-fueled-by-pop-culture-collectibles-and-kidu); Viral Nation Kidult Analysis (Sep 2025) — [link](https://www.viralnation.com/resources/blog/the-kidult-toy-craze) |

---

## Project Structure

```
kidult-rubric/
├── kidult_rubric/
│   ├── __init__.py       # Package exports
│   ├── scorer.py         # Core scoring engine + ProductScore dataclass
│   ├── keywords.py       # Adult/child keyword lists (versioned)
│   └── cli.py            # Command-line interface
├── examples/
│   ├── score_all_products.py   # All Smartivity + competitor products
│   └── products_template.csv  # CSV template for batch scoring
├── tests/
│   └── test_scorer.py
├── .github/workflows/ci.yml
├── requirements.txt
├── setup.py
└── README.md
```

---

## Known Limitations

1. **Amazon scraping is not guaranteed** — rate limits, CAPTCHAs, and regional restrictions can block D4 auto-scoring. Use manual D4 scoring or the Keepa API as a fallback.
2. **D4 keyword lists were calibrated on English-language reviews**. For Amazon.de or other non-English marketplaces, the keyword lists may need translated equivalents.
3. **D1 build time** is sometimes not stated on Amazon listings — use manufacturer website or product manual as the source for the time criterion.
4. **This rubric scores adult market fit, not sales potential**. A product can score HIGH and still not sell if pricing, distribution, or brand awareness are misaligned.

---

## License

MIT — see [LICENSE](LICENSE).

---

*Built as part of the Smartivity Kidult Market Analysis, April 2026.*
*Rubric version 2.0 — debiased D1 and D4 from v1.0.*

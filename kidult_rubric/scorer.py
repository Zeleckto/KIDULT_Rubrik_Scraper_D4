"""
kidult_rubric.scorer
====================
Core scoring engine for the Smartivity Kidult Rubric.

The rubric scores any toy/collectible product on four dimensions (D1–D4),
each anchored to published market research. Total score (4–12) maps to
HIGH / MED+ / MED / LOW kidult adult-market fit.

Rubric Version: 2.0 (debiased — geography-neutral D4)
Authors: Derived from Smartivity market analysis, April 2026
"""

from __future__ import annotations

import time
import logging
from dataclasses import dataclass, field
from typing import Optional

import requests
from bs4 import BeautifulSoup

from .keywords import ADULT_KEYWORDS, CHILD_KEYWORDS

logger = logging.getLogger(__name__)

# ---------------------------------------------------------------------------
# Scoring band thresholds
# ---------------------------------------------------------------------------
BAND_HIGH  = 10   # 10–12 → HIGH
BAND_MEDP  = 9    #   9   → MED+
BAND_MED   = 7    # 7–8   → MED
# < 7              → LOW

# ---------------------------------------------------------------------------
# HTTP helpers
# ---------------------------------------------------------------------------
_HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/120.0.0.0 Safari/537.36"
    ),
    "Accept-Language": "en-US,en;q=0.9",
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
}

MARKETPLACE_HOSTS = {
    "com": "https://www.amazon.com",
    "co.uk": "https://www.amazon.co.uk",
    "in":   "https://www.amazon.in",
    "de":   "https://www.amazon.de",
    "ca":   "https://www.amazon.ca",
    "com.au": "https://www.amazon.com.au",
}

# Adult age-label phrases (exact substring match, case-insensitive)
ADULT_AGE_LABELS = [
    "18+", "ages 18", "for adults", "adults welcome",
    "8-99", "8 to 99", "14+", "ages 14",
    "adult collector", "for adult",
]


def _fetch(url: str, timeout: int = 12) -> Optional[BeautifulSoup]:
    """GET url, return BeautifulSoup or None on failure."""
    try:
        r = requests.get(url, headers=_HEADERS, timeout=timeout)
        if r.status_code == 200:
            return BeautifulSoup(r.text, "html.parser")
        logger.warning("HTTP %s for %s", r.status_code, url)
    except requests.RequestException as exc:
        logger.warning("Request failed for %s: %s", url, exc)
    return None


# ---------------------------------------------------------------------------
# D4: Verified Adult Purchase Signal
# ---------------------------------------------------------------------------

def fetch_product_page(asin: str, marketplace: str = "com") -> Optional[BeautifulSoup]:
    host = MARKETPLACE_HOSTS.get(marketplace, MARKETPLACE_HOSTS["com"])
    return _fetch(f"{host}/dp/{asin}")


def fetch_reviews(asin: str, marketplace: str = "com", page: int = 1) -> list[str]:
    """Return up to 20 review texts for the given ASIN."""
    host = MARKETPLACE_HOSTS.get(marketplace, MARKETPLACE_HOSTS["com"])
    url = f"{host}/product-reviews/{asin}?sortBy=recent&pageNumber={page}"
    soup = _fetch(url)
    if not soup:
        return []
    spans = soup.select('span[data-hook="review-body"]')
    return [s.get_text(separator=" ").lower().strip() for s in spans[:20]]


def detect_adult_label(soup: Optional[BeautifulSoup]) -> bool:
    """Return True if the listing page contains an explicit adult age label."""
    if soup is None:
        return False
    text = soup.get_text(separator=" ").lower()
    return any(label in text for label in ADULT_AGE_LABELS)


def compute_adult_ratio(reviews: list[str]) -> float:
    """
    Keyword-based adult purchase signal ratio.

    adult_ratio = adult_keyword_hits / (adult_hits + child_hits)

    Returns 0.0 if no keywords found (insufficient review data).
    """
    all_text = " ".join(reviews)
    adult_n = sum(all_text.count(kw) for kw in ADULT_KEYWORDS)
    child_n = sum(all_text.count(kw) for kw in CHILD_KEYWORDS)
    total = adult_n + child_n
    return round(adult_n / total, 3) if total > 0 else 0.0


def score_d4_from_data(adult_ratio: float, age_label_found: bool) -> int:
    """
    Apply D4 scoring rule (deterministic, no human judgment).

    Score 3: explicit adult age label OR adult_ratio > 0.40
    Score 2: adult_ratio 0.25–0.40 AND adult language in description
    Score 1: adult_ratio < 0.25 AND no adult age label
    """
    if age_label_found or adult_ratio > 0.40:
        return 3
    if adult_ratio >= 0.25:
        return 2
    return 1


def score_d4_from_amazon(
    asin: str,
    marketplace: str = "com",
    delay: float = 2.5,
) -> dict:
    """
    Fetch Amazon listing + reviews for *asin* and return D4 score + raw data.

    Parameters
    ----------
    asin        : Amazon Standard Identification Number (10 chars)
    marketplace : Amazon marketplace suffix — 'com', 'co.uk', 'in', 'de', etc.
    delay       : Seconds to wait between requests (be polite; avoid 503s)

    Returns
    -------
    dict with keys:
        asin, marketplace, adult_count, child_count, adult_ratio,
        age_label_found, D4_score, source_url
    """
    logger.info("Scoring D4 for ASIN %s on amazon.%s", asin, marketplace)

    host = MARKETPLACE_HOSTS.get(marketplace, MARKETPLACE_HOSTS["com"])
    product_url = f"{host}/dp/{asin}"

    soup = fetch_product_page(asin, marketplace)
    time.sleep(delay)

    age_label = detect_adult_label(soup)
    reviews = fetch_reviews(asin, marketplace)
    time.sleep(delay)

    all_text = " ".join(reviews)
    adult_n = sum(all_text.count(kw) for kw in ADULT_KEYWORDS)
    child_n = sum(all_text.count(kw) for kw in CHILD_KEYWORDS)
    ratio = compute_adult_ratio(reviews)
    d4 = score_d4_from_data(ratio, age_label)

    return {
        "asin": asin,
        "marketplace": marketplace,
        "adult_count": adult_n,
        "child_count": child_n,
        "adult_ratio": ratio,
        "age_label_found": age_label,
        "D4_score": d4,
        "source_url": product_url,
        "reviews_sampled": len(reviews),
    }


# ---------------------------------------------------------------------------
# Full 4-Dimension Score
# ---------------------------------------------------------------------------

@dataclass
class ProductScore:
    """
    Holds all four dimension scores and derived metadata for one product.

    Attributes
    ----------
    product_name : str
        Human-readable product name.
    asin : str, optional
        Amazon ASIN (used for automated D4 scoring).
    marketplace : str
        Amazon marketplace for D4 fetch ('com', 'co.uk', 'in', ...).

    D1 (Assembly Complexity / Flow State)
    --------------------------------------
    Score 3: >500 parts AND ≥3 interconnected mechanisms AND >3 h build
    Score 2: 100–500 parts, 1–2 mechanisms, 60–180 min
    Score 1: <100 parts OR <30 min OR trivial assembly
    Source: Csikszentmihalyi (1990) flow theory; Blanche et al. AJOT (2024)

    D2 (Adult Survey Category Match)
    ----------------------------------
    Score 3: Top-2 adult self-purchase category — building sets (61%) or
             board games (65%) [Toy Association, 2022]
    Score 2: Secondary — collectibles (53%), explorative toys (+19% Circana 2025)
    Score 1: No match in adult self-purchase survey data
    Source: Toy Association 2022; Numerator Verified Voices Nov 2025

    D3 (Display & Social Currency Value)
    --------------------------------------
    Score 3: Kinetic moving parts + permanent structure + desk-scale display
    Score 2: Stationary but aesthetically interesting display or desk organiser
    Score 1: No display value, consumable, or bulky/non-desk-scale
    Source: Into The Minds (Sep 2025); Licensing International (Oct 2025)

    D4 (Verified Adult Purchase Signal)
    -------------------------------------
    Score 3: Explicit adult age label on Amazon ('18+', 'Ages 8-99+') OR
             adult review keyword ratio > 40%
    Score 2: Adult language in description without explicit label;
             adult review ratio 25–40%
    Score 1: Child-only language; adult ratio < 25%
    Source: Amazon listing page (observable, geography-neutral, automated)
    """

    product_name: str
    d1: int = 0
    d2: int = 0
    d3: int = 0
    d4: int = 0

    asin: Optional[str] = None
    marketplace: str = "com"

    # D4 raw data (populated when scored from Amazon)
    adult_ratio: Optional[float] = None
    age_label_found: Optional[bool] = None
    reviews_sampled: Optional[int] = None
    d4_source_url: Optional[str] = None
    d4_notes: str = ""

    # D1–D3 justification text
    d1_notes: str = ""
    d2_notes: str = ""
    d3_notes: str = ""

    collection: str = ""

    @property
    def total(self) -> int:
        return self.d1 + self.d2 + self.d3 + self.d4

    @property
    def band(self) -> str:
        t = self.total
        if t >= BAND_HIGH:
            return "HIGH"
        if t == BAND_MEDP:
            return "MED+"
        if t >= BAND_MED:
            return "MED"
        return "LOW"

    def to_dict(self) -> dict:
        return {
            "product_name": self.product_name,
            "collection": self.collection,
            "asin": self.asin,
            "marketplace": self.marketplace,
            "D1_flow": self.d1,
            "D2_survey": self.d2,
            "D3_display": self.d3,
            "D4_adult_signal": self.d4,
            "total": self.total,
            "band": self.band,
            "adult_ratio": self.adult_ratio,
            "age_label_found": self.age_label_found,
            "d4_source_url": self.d4_source_url,
            "d1_notes": self.d1_notes,
            "d2_notes": self.d2_notes,
            "d3_notes": self.d3_notes,
            "d4_notes": self.d4_notes,
        }


def auto_score_d4(product: ProductScore, delay: float = 2.5) -> ProductScore:
    """
    Fetch D4 score from Amazon for *product* (must have .asin set).
    Mutates and returns the product in-place.
    """
    if not product.asin:
        raise ValueError(f"No ASIN set for '{product.product_name}' — cannot auto-score D4.")

    data = score_d4_from_amazon(product.asin, product.marketplace, delay)
    product.d4 = data["D4_score"]
    product.adult_ratio = data["adult_ratio"]
    product.age_label_found = data["age_label_found"]
    product.reviews_sampled = data["reviews_sampled"]
    product.d4_source_url = data["source_url"]
    return product


def score_products(
    products: list[ProductScore],
    auto_d4: bool = False,
    delay: float = 2.5,
) -> list[ProductScore]:
    """
    Score a list of ProductScore objects.

    Parameters
    ----------
    products : list of ProductScore
        Products with D1, D2, D3 pre-filled. D4 can be pre-filled or
        computed automatically.
    auto_d4  : bool
        If True, fetch D4 from Amazon for any product with an ASIN.
        Requires internet access. Uses *delay* seconds between requests.
    delay    : float
        Seconds between Amazon requests when auto_d4=True.

    Returns
    -------
    list of ProductScore, sorted by total score descending.
    """
    if auto_d4:
        for prod in products:
            if prod.asin and prod.d4 == 0:
                try:
                    auto_score_d4(prod, delay)
                except Exception as exc:
                    logger.error("D4 auto-score failed for %s: %s", prod.product_name, exc)

    return sorted(products, key=lambda p: p.total, reverse=True)

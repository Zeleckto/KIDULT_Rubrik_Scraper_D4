"""
kidult_rubric
=============
A data-driven rubric for scoring toy/collectible products on adult (kidult)
market fit across four falsifiable, cited dimensions.

Quick start
-----------
    from kidult_rubric import ProductScore, score_products

    products = [
        ProductScore(
            product_name="Smartivity Pinball Machine",
            asin="B08P5XGHJG",
            d1=2, d2=3, d3=3,   # D4 will be fetched from Amazon
            collection="Mechanical Marvels",
        ),
    ]
    results = score_products(products, auto_d4=True)
    for p in results:
        print(p.product_name, p.total, p.band)

CLI usage
---------
    # Score a single ASIN (D1/D2/D3 manual; D4 automated)
    kidult-score --asin B08P5XGHJG --d1 2 --d2 3 --d3 3

    # Score a CSV of products
    kidult-score --csv products.csv --output results.csv --auto-d4
"""

__version__ = "1.0.0"
__author__  = "Smartivity Analysis Team"

from .scorer import (
    ProductScore,
    score_products,
    auto_score_d4,
    score_d4_from_amazon,
    BAND_HIGH, BAND_MEDP, BAND_MED,
)
from .keywords import ADULT_KEYWORDS, CHILD_KEYWORDS

__all__ = [
    "ProductScore",
    "score_products",
    "auto_score_d4",
    "score_d4_from_amazon",
    "ADULT_KEYWORDS",
    "CHILD_KEYWORDS",
    "BAND_HIGH", "BAND_MEDP", "BAND_MED",
]

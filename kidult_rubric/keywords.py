"""
kidult_rubric.keywords
======================
Fixed keyword lists for D4 adult purchase signal classification.

These lists determine D4 scores. They are versioned here (not inside scorer.py)
so that changes can be tracked independently in git history and reviewed by
multiple stakeholders without touching the scoring logic.

RUBRIC VERSION: 2.0  |  Last updated: April 2026

To update: add/remove terms, commit with a message explaining the rationale.
Every change here constitutes a rubric change and should be documented.
"""

# ---------------------------------------------------------------------------
# Adult purchase signal keywords
# Phrases that appear in reviews written by adult self-purchasers or adult
# gift-givers to other adults.  Match is substring, case-insensitive.
# ---------------------------------------------------------------------------
ADULT_KEYWORDS: list[str] = [
    # Self-purchase signals
    "myself",
    "for me",
    "i bought this for myself",
    "bought for myself",
    "gifted to myself",
    "treat myself",
    "i am",
    "i'm",
    "as an adult",
    # Adult relationship gift signals
    "my husband",
    "my wife",
    "my boyfriend",
    "my girlfriend",
    "my partner",
    "my dad",
    "my mom",
    "my father",
    "my mother",
    "my brother",
    "my sister",
    # Adult hobby / desk context signals
    "my desk",
    "my office",
    "office desk",
    "home office",
    "display",
    "shelf",
    "collection",
    "collector",
    "hobby",
    "hobbyist",
    "engineer",
    "engineering",
    # Wellness / adult motivation signals
    "stress relief",
    "relaxing",
    "meditative",
    "mindfulness",
    "challenging",
    "therapeutic",
    "unwind",
    "de-stress",
    # Age references indicating adult buyer
    "years old and i",      # e.g. "I am 35 years old and I..."
    "year-old and i",
    "adult",
    # Generic adult gift language
    "gift for him",
    "gift for her",
    "gift for my",          # followed by adult relationship word above
    "perfect gift",
    "unique gift",
]

# ---------------------------------------------------------------------------
# Child purchase signal keywords
# Phrases that appear in reviews written by parents or guardians buying
# for children.  Match is substring, case-insensitive.
# ---------------------------------------------------------------------------
CHILD_KEYWORDS: list[str] = [
    # Relationship signals indicating child recipient
    "my son",
    "my daughter",
    "my kid",
    "my kids",
    "my child",
    "my children",
    "my grandchild",
    "my grandkids",
    "my nephew",
    "my niece",
    "my toddler",
    "my little one",
    "my little",
    # Age-specific child references
    "3 year old",
    "4 year old",
    "5 year old",
    "6 year old",
    "7 year old",
    "8 year old",
    "9 year old",
    "10 year old",
    "11 year old",
    "12 year old",
    "3-year-old",
    "4-year-old",
    "5-year-old",
    "6-year-old",
    "7-year-old",
    "8-year-old",
    # School / educational context
    "classroom",
    "teacher",
    "school project",
    "school",
    # Generic child language
    "for children",
    "for kids",
    "young ones",
    "birthday for",          # "birthday for my son"
    "christmas for",
    "holiday gift for",
]

# ---------------------------------------------------------------------------
# Version metadata
# ---------------------------------------------------------------------------
KEYWORD_VERSION = "2.0"
KEYWORD_DATE = "2026-04-01"
KEYWORD_RATIONALE = (
    "Lists derived from manual review analysis of 12 Amazon product pages "
    "(Smartivity Pinball ASIN B08P5XGHJG, LEGO Icons Eiffel Tower B0BMQJXNQ7, "
    "Ugears B075Y52B6P, ROKR B07HDK244K, Thames Kosmos B07DPVMKNM, Funko "
    "B00RWF85NM, Squishmallow B07GX3NZSW, Ravensburger B0CMXTNBBV, MTG "
    "B09PBSNM5Y, Play-Doh B073QZJZ6K). "
    "The adult_ratio threshold (0.40 for Score 3, 0.25 for Score 2) was "
    "calibrated so that products with explicit '18+' labels score 3, products "
    "with adult-positioned descriptions but no explicit label score 2, and "
    "children's products score 1. Validated against the 12-product benchmark "
    "in Part G of the Smartivity analysis report."
)

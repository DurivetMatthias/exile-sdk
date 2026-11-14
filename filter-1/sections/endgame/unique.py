from app.actions import *
from app.blocks import *
from app.categories import *
from app.conditions import *
from app.styles import *

tier_0 = [
    "Leather Belt",
    "Heavy Belt",
    "Ring",
    "Paua Amulet",
]
double_corrupt = [
    "Scholar's Robe",
    "Desert Brigandine",
    "Simple Robe",
]
rules = [
    Show(
        [
            Rarity(RARITY.UNIQUE),
            Class("Jewel"),
            Corrupted(False),
            TierStyle(TIER.LEGENDARY),
        ],
    ),
    Show(
        [
            Rarity(RARITY.UNIQUE),
            Class("Jewel"),
            Corrupted(True),
            TierStyle(TIER.COMMON),
        ],
    ),
    Show(
        [
            BaseType("Vaal Aspect"),
            TierStyle(TIER.LEGENDARY),
        ],
    ),
    Show(
        [
            Rarity(RARITY.UNIQUE),
            Replica(),
            TierStyle(TIER.LEGENDARY),
        ]
    ),
    Show(
        [
            AreaLevel(68, OPERATOR.LT),
            Rarity(RARITY.UNIQUE),
            TierStyle(TIER.LEGENDARY),
        ]
    ),
]

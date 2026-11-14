from app.actions import *
from app.blocks import *
from app.categories import *
from app.conditions import *
from app.styles import *

exceptional_gems = [
    "Empower Support",
    "Enlighten Support",
    "Enhance Support",
]
rules = [
    Show([MultiBaseType(exceptional_gems), TierStyle(TIER.LEGENDARY)]),
    Show(
        [
            Class("Support Gems"),
            BaseType("Awakened", OPERATOR.CONTAINS),
            TierStyle(TIER.LEGENDARY),
        ]
    ),
    Show(
        [
            Class("Support Gems"),
            BaseType("Exceptional", OPERATOR.CONTAINS),
            TierStyle(TIER.LEGENDARY),
        ]
    ),
    Show([AreaLevel(30, OPERATOR.LTE), MultiBaseType(["Righteous Fire", "Fire Trap"])]),
    Show([MultiClass(["Support Gems", "Skill Gems"]), Quality()]),
    Show([MultiClass(["Support Gems", "Skill Gems"]), AreaLevel(1, OPERATOR.EXACT)]),
    Hide([Class("Support Gems")]),
    Hide([Class("Skill Gems")]),
]

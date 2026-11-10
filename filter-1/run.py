from app import filter
from app.actions import *
from app.blocks import *
from app.categories import *
from app.conditions import *
from sections.endgame import card, currency, essence, gem, heist, scrolls, unique
from sections.leveling import flasks, spectral_throw, vendor
from toggles import *

rules = [
    Hide([GearClasses()]),
    Hide([WeaponClasses()]),
    Hide([OffhandClasses()]),
    Hide([JewelryClasses()]),
    Hide([FlaskClasses()]),
    Hide([Class("Jewels")]),
    Hide([Class("Map")]),
]

if BODY_TOGGLES.ANY_ARMOUR in toggles:
    rules.append(
        Show(
            [
                PureArmour(),
                Class("Body Armour"),
                Rarity(RARITY.RARE, OPERATOR.LTE),
                TierStyle(TIER.EPIC),
            ]
        )
    )

if BODY_TOGGLES.SIX_LINK in toggles:
    rules.append(
        Show(
            [
                Class("Body Armour"),
                LinkedSockets(6),
                Rarity(RARITY.RARE, OPERATOR.LTE),
                TierStyle(TIER.LEGENDARY),
            ]
        )
    )

if BODY_TOGGLES.CLOAK_OF_FLAME in toggles:
    rules.append(
        Show(
            [
                BaseType("Scholar's Robe"),
                Rarity(RARITY.UNIQUE),
                TierStyle(TIER.LEGENDARY),
            ]
        )
    )

if BODY_TOGGLES.LIGHTNING_COIL in toggles:
    rules.append(
        Show(
            [
                BaseType("Desert Brigandine"),
                Rarity(RARITY.UNIQUE),
                TierStyle(TIER.LEGENDARY),
            ]
        )
    )

if BOOTS_TOGGLES.ANY_ARMOUR in toggles:
    rules.append(
        Show(
            [
                PureArmour(),
                Class("Boots"),
                Rarity(RARITY.RARE, OPERATOR.LTE),
                TierStyle(TIER.EPIC),
            ]
        )
    )

if BOOTS_TOGGLES.FOUR_LINK in toggles:
    rules.append(
        Show(
            [
                PureArmour(),
                Class("Boots"),
                LinkedSockets(4),
                Rarity(RARITY.RARE, OPERATOR.LTE),
                TierStyle(TIER.EPIC),
            ]
        )
    )

if BOOTS_TOGGLES.LEVIATHAN_85 in toggles:
    rules.append(
        Show(
            [
                BaseType("Leviathan Greaves"),
                ItemLevel(85),
                Rarity(RARITY.RARE, OPERATOR.LTE),
                TierStyle(TIER.EPIC),
            ]
        )
    )

if BOOTS_TOGGLES.LEVIATHAN_86 in toggles:
    rules.append(
        Show(
            [
                BaseType("Leviathan Greaves"),
                ItemLevel(86),
                Rarity(RARITY.RARE, OPERATOR.LTE),
                TierStyle(TIER.EPIC),
            ]
        )
    )

if GLOVES_TOGGLES.ANY_ARMOUR in toggles:
    rules.append(
        Show(
            [
                PureArmour(),
                Class("Gloves"),
                Rarity(RARITY.RARE, OPERATOR.LTE),
                TierStyle(TIER.EPIC),
            ]
        )
    )

if GLOVES_TOGGLES.FOUR_LINK in toggles:
    rules.append(
        Show(
            [
                PureArmour(),
                Class("Gloves"),
                LinkedSockets(4),
                Rarity(RARITY.RARE, OPERATOR.LTE),
                TierStyle(TIER.EPIC),
            ]
        )
    )

if GLOVES_TOGGLES.LEVIATHAN_85 in toggles:
    rules.append(
        Show(
            [
                BaseType("Leviathan Gauntlets"),
                ItemLevel(85),
                Rarity(RARITY.RARE, OPERATOR.LTE),
                TierStyle(TIER.EPIC),
            ]
        )
    )

if HELMET_TOGGLES.ANY_ARMOUR in toggles:
    rules.append(
        Show(
            [
                PureArmour(),
                Class("Helmets"),
                Rarity(RARITY.RARE, OPERATOR.LTE),
                TierStyle(TIER.EPIC),
            ]
        )
    )

if HELMET_TOGGLES.FOUR_LINK in toggles:
    rules.append(
        Show(
            [
                PureArmour(),
                Class("Helmets"),
                LinkedSockets(4),
                Rarity(RARITY.RARE, OPERATOR.LTE),
                TierStyle(TIER.EPIC),
            ]
        )
    )

if HELMET_TOGGLES.GIANTSLAYER_85 in toggles:
    rules.append(
        Show(
            [
                BaseType("Giantslayer Helmet"),
                ItemLevel(85),
                Rarity(RARITY.RARE, OPERATOR.LTE),
                TierStyle(TIER.EPIC),
            ]
        )
    )

if HELMET_TOGGLES.INFLUENCED in toggles:
    rules.append(Show([Influenced(), Class("Helmets"), TierStyle(TIER.EPIC)]))

if SCEPTRE_TOGGLES.ANY in toggles:
    rules.append(
        Show(
            [
                Class("Sceptres"),
                Rarity(RARITY.RARE, OPERATOR.LTE),
                TierStyle(TIER.EPIC),
            ]
        )
    )

if SCEPTRE_TOGGLES.VOID in toggles:
    rules.append(
        Show(
            [
                BaseType("Void Sceptre"),
                Rarity(RARITY.RARE, OPERATOR.LTE),
                TierStyle(TIER.EPIC),
            ]
        )
    )

if SCEPTRE_TOGGLES.VOID_85 in toggles:
    rules.append(
        Show(
            [
                BaseType("Void Sceptre"),
                ItemLevel(85),
                Rarity(RARITY.RARE, OPERATOR.LTE),
                TierStyle(TIER.EPIC),
            ]
        )
    )

if SHIELD_TOGGLES.ANY_ARMOUR in toggles:
    rules.append(
        Show(
            [
                PureArmour(),
                Class("Shields"),
                Rarity(RARITY.RARE, OPERATOR.LTE),
                TierStyle(TIER.EPIC),
            ]
        )
    )

if SHIELD_TOGGLES.COLOSSAL_85 in toggles:
    rules.append(
        Show(
            [
                BaseType("Colossal Tower Shield"),
                ItemLevel(85),
                Rarity(RARITY.RARE, OPERATOR.LTE),
                TierStyle(TIER.EPIC),
            ]
        )
    )

if SHIELD_TOGGLES.INFLUENCED in toggles:
    rules.append(Show([Influenced(), Class("Shields"), TierStyle(TIER.EPIC)]))

if SHIELD_TOGGLES.INFLUENCED_COLOSSAL in toggles:
    rules.append(
        Show(
            [
                Influenced(),
                BaseType("Colossal Tower Shield"),
                TierStyle(
                    TIER.LEGENDARY,
                ),
            ]
        )
    )

if SHIELD_TOGGLES.INFLUENCED_PINNACLE in toggles:
    rules.append(
        Show(
            [
                Influenced(),
                BaseType("Pinnacle Tower Shield"),
                TierStyle(TIER.LEGENDARY),
            ]
        )
    )

if RING_TOGGLES.RUBY in toggles:
    rules.append(
        Show(
            [
                BaseType("Ruby Ring"),
                Rarity(RARITY.RARE, OPERATOR.LTE),
                TierStyle(TIER.EPIC),
            ]
        )
    )

if RING_TOGGLES.AMETHYST in toggles:
    rules.append(
        Show(
            [
                BaseType("Amethyst Ring"),
                Rarity(RARITY.RARE, OPERATOR.LTE),
                TierStyle(TIER.EPIC),
            ]
        )
    )

if RING_TOGGLES.AMETHYST_84 in toggles:
    rules.append(
        Show(
            [
                BaseType("Amethyst Ring"),
                ItemLevel(84),
                Rarity(RARITY.RARE, OPERATOR.LTE),
                TierStyle(TIER.EPIC),
            ]
        )
    )

if RING_TOGGLES.KALANDRA in toggles:
    rules.append(
        Show(
            [
                BaseType("Ring"),
                Rarity(RARITY.UNIQUE),
                TierStyle(TIER.LEGENDARY),
            ]
        )
    )

if BELT_TOGGLES.LEATHER in toggles:
    rules.append(
        Show(
            [
                BaseType("Leather Belt"),
                Rarity(RARITY.RARE, OPERATOR.LTE),
                TierStyle(TIER.EPIC),
            ]
        )
    )

if BELT_TOGGLES.LEATHER_84 in toggles:
    rules.append(
        Show(
            [
                BaseType("Leather Belt"),
                ItemLevel(84),
                Rarity(RARITY.RARE, OPERATOR.LTE),
                TierStyle(TIER.EPIC),
            ]
        )
    )

if BELT_TOGGLES.IMMORTAL_FLESH in toggles:
    rules.append(
        Show(
            [
                BaseType("Leather Belt"),
                Rarity(RARITY.UNIQUE),
                TierStyle(TIER.LEGENDARY),
            ]
        )
    )

if BELT_TOGGLES.MAGEBLOOD in toggles:
    rules.append(
        Show(
            [
                BaseType("Heavy Belt"),
                Rarity(RARITY.UNIQUE),
                TierStyle(TIER.LEGENDARY),
            ]
        )
    )

if BELT_TOGGLES.HEADHUNTER in toggles:
    rules.append(
        Show(
            [
                BaseType("Leather Belt"),
                Rarity(RARITY.UNIQUE),
                TierStyle(TIER.LEGENDARY),
            ]
        )
    )

if AMULET_TOGGLES.JADE in toggles:
    rules.append(
        Show(
            [
                BaseType("Jade Amulet"),
                Rarity(RARITY.RARE, OPERATOR.LTE),
                TierStyle(TIER.EPIC),
            ]
        )
    )

if AMULET_TOGGLES.LAPIS in toggles:
    rules.append(
        Show(
            [
                BaseType("Lapis Amulet"),
                Rarity(RARITY.RARE, OPERATOR.LTE),
                TierStyle(TIER.EPIC),
            ]
        )
    )

if AMULET_TOGGLES.TURQUOISE in toggles:
    rules.append(
        Show(
            [
                BaseType("Turquoise Amulet"),
                Rarity(RARITY.RARE, OPERATOR.LTE),
                TierStyle(TIER.EPIC),
            ]
        )
    )

if AMULET_TOGGLES.ONYX in toggles:
    rules.append(
        Show(
            [
                BaseType("Onyx Amulet"),
                Rarity(RARITY.RARE, OPERATOR.LTE),
                TierStyle(TIER.EPIC),
            ]
        )
    )

if AMULET_TOGGLES.TURQUOISE_84 in toggles:
    rules.append(
        Show(
            [
                BaseType("Turquoise Amulet"),
                ItemLevel(84),
                Rarity(RARITY.RARE, OPERATOR.LTE),
                TierStyle(TIER.EPIC),
            ]
        )
    )

if AMULET_TOGGLES.ONYX_84 in toggles:
    rules.append(
        Show(
            [
                BaseType("Onyx Amulet"),
                ItemLevel(84),
                Rarity(RARITY.RARE, OPERATOR.LTE),
                TierStyle(TIER.EPIC),
            ]
        )
    )

if AMULET_TOGGLES.TALISMAN in toggles:
    rules.append(Show([BaseType("Talisman", OPERATOR.CONTAINS), TierStyle(TIER.EPIC)]))

if AMULET_TOGGLES.SIMPLEX in toggles:
    rules.append(
        Show(
            [
                BaseType("Simplex Amulet", OPERATOR.CONTAINS),
                TierStyle(TIER.LEGENDARY),
            ]
        )
    )

if AMULET_TOGGLES.DESTINY_OF_DEFIANCE in toggles:
    rules.append(
        Show(
            [
                BaseType("Paua Amulet"),
                Rarity(RARITY.UNIQUE),
                TierStyle(
                    TIER.LEGENDARY,
                ),
            ]
        )
    )

if FLASK_TOGGLES.DIVINE in toggles:
    rules.append(Show([BaseType("Divine Life Flask"), TierStyle(TIER.COMMON)]))

if FLASK_TOGGLES.QUICKSILVER in toggles:
    rules.append(
        Show(
            [
                BaseType("Quicksilver Flask"),
                Rarity(RARITY.MAGIC, OPERATOR.LTE),
                TierStyle(TIER.EPIC),
            ]
        )
    )

if FLASK_TOGGLES.QUARTZ in toggles:
    rules.append(
        Show(
            [
                BaseType("Quartz Flask"),
                Rarity(RARITY.MAGIC, OPERATOR.LTE),
                TierStyle(TIER.EPIC),
            ]
        )
    )

if FLASK_TOGGLES.SILVER in toggles:
    rules.append(
        Show(
            [
                BaseType("Silver Flask"),
                Rarity(RARITY.MAGIC, OPERATOR.LTE),
                TierStyle(TIER.EPIC),
            ]
        )
    )

if FLASK_TOGGLES.GRANITE in toggles:
    rules.append(
        Show(
            [
                BaseType("Granite Flask"),
                Rarity(RARITY.MAGIC, OPERATOR.LTE),
                TierStyle(TIER.EPIC),
            ]
        )
    )

if FLASK_TOGGLES.QUICKSILVER_80 in toggles:
    rules.append(
        Show(
            [
                BaseType("Quicksilver Flask"),
                ItemLevel(80),
                Rarity(RARITY.MAGIC, OPERATOR.LTE),
                TierStyle(TIER.EPIC),
            ]
        )
    )

if FLASK_TOGGLES.QUARTZ_80 in toggles:
    rules.append(
        Show(
            [
                BaseType("Quartz Flask"),
                ItemLevel(80),
                Rarity(RARITY.MAGIC, OPERATOR.LTE),
                TierStyle(TIER.EPIC),
            ]
        )
    )

if FLASK_TOGGLES.SILVER_80 in toggles:
    rules.append(
        Show(
            [
                BaseType("Silver Flask"),
                ItemLevel(80),
                Rarity(RARITY.MAGIC, OPERATOR.LTE),
                TierStyle(TIER.EPIC),
            ]
        )
    )

if FLASK_TOGGLES.GRANITE_80 in toggles:
    rules.append(
        Show(
            [
                BaseType("Granite Flask"),
                ItemLevel(80),
                Rarity(RARITY.MAGIC, OPERATOR.LTE),
                TierStyle(TIER.EPIC),
            ]
        )
    )

if FLASK_TOGGLES.QUICKSILVER_85 in toggles:
    rules.append(
        Show(
            [
                BaseType("Quicksilver Flask"),
                ItemLevel(85),
                Rarity(RARITY.MAGIC, OPERATOR.LTE),
                TierStyle(TIER.EPIC),
            ]
        )
    )

if FLASK_TOGGLES.QUARTZ_85 in toggles:
    rules.append(
        Show(
            [
                BaseType("Quartz Flask"),
                ItemLevel(85),
                Rarity(RARITY.MAGIC, OPERATOR.LTE),
                TierStyle(TIER.EPIC),
            ]
        )
    )

if FLASK_TOGGLES.SILVER_85 in toggles:
    rules.append(
        Show(
            [
                BaseType("Silver Flask"),
                ItemLevel(85),
                Rarity(RARITY.MAGIC, OPERATOR.LTE),
                TierStyle(TIER.EPIC),
            ]
        )
    )

if FLASK_TOGGLES.GRANITE_85 in toggles:
    rules.append(
        Show(
            [
                BaseType("Granite Flask"),
                ItemLevel(85),
                Rarity(RARITY.MAGIC, OPERATOR.LTE),
                TierStyle(TIER.EPIC),
            ]
        )
    )

if JEWEL_TOGGLES.CRIMSON in toggles:
    rules.append(Show([BaseType("Crimson Jewel"), TierStyle(TIER.COMMON)]))

if JEWEL_TOGGLES.VIRIDIAN in toggles:
    rules.append(Show([BaseType("Viridian Jewel"), TierStyle(TIER.COMMON)]))

if JEWEL_TOGGLES.COBALT in toggles:
    rules.append(Show([BaseType("Cobalt Jewel"), TierStyle(TIER.COMMON)]))

if JEWEL_TOGGLES.FRACTURED in toggles:
    rules.append(Show([FracturedItem(), Class("Jewel"), TierStyle(TIER.EPIC)]))

if JEWEL_TOGGLES.MEDIUM_FIRE in toggles:
    rules.append(
        Show(
            [
                BaseType("Medium Cluster Jewel"),
                EnchantmentPassiveNode("Fire Damage over Time"),
                TierStyle(TIER.EPIC),
            ]
        )
    )

if JEWEL_TOGGLES.MEDIUM_FIRE_5 in toggles:
    rules.append(
        Show(
            [
                BaseType("Medium Cluster Jewel"),
                EnchantmentPassiveNode("Fire Damage over Time"),
                EnchantmentPassiveNum(5, OPERATOR.LTE),
                TierStyle(TIER.LEGENDARY),
            ]
        )
    )

if JEWEL_TOGGLES.LARGE_FIRE in toggles:
    rules.append(
        Show(
            [
                BaseType("Large Cluster Jewel"),
                EnchantmentPassiveNode("Fire Damage"),
                TierStyle(TIER.EPIC),
            ]
        )
    )

if JEWEL_TOGGLES.LARGE_FIRE_8 in toggles:
    rules.append(
        Show(
            [
                BaseType("Large Cluster Jewel"),
                EnchantmentPassiveNode("Fire Damage"),
                EnchantmentPassiveNum(8, OPERATOR.LTE),
                TierStyle(TIER.LEGENDARY),
            ]
        )
    )

if JEWEL_TOGGLES.SMALL_RESERVATION in toggles:
    rules.append(
        Show(
            [
                BaseType("Small Cluster Jewel"),
                EnchantmentPassiveNode("Reservation Efficiency"),
                TierStyle(TIER.EPIC),
            ]
        )
    )

if JEWEL_TOGGLES.SMALL_RESERVATION_3 in toggles:
    rules.append(
        Show(
            [
                BaseType("Small Cluster Jewel"),
                EnchantmentPassiveNode("Reservation Efficiency"),
                EnchantmentPassiveNum(3, OPERATOR.EXACT),
                TierStyle(TIER.LEGENDARY),
            ]
        )
    )

if JEWEL_TOGGLES.CLUSTER_ANY in toggles:
    rules.append(Show([BaseType("Cluster Jewel", OPERATOR.CONTAINS)]))

if MAP_TOGGLES.ANY in toggles:
    rules.append(Show([Class("Map"), TierStyle(TIER.EPIC)]))

if MAP_TOGGLES.T1 in toggles:
    rules.append(Show([Class("Map"), MapTier(1, OPERATOR.EXACT), TierStyle(TIER.EPIC)]))

if MAP_TOGGLES.T14 in toggles:
    rules.append(Show([Class("Map"), MapTier(14), TierStyle(TIER.EPIC)]))

if MAP_TOGGLES.T15 in toggles:
    rules.append(Show([Class("Map"), MapTier(15), TierStyle(TIER.EPIC)]))

if MAP_TOGGLES.T16 in toggles:
    rules.append(Show([Class("Map"), MapTier(16), TierStyle(TIER.EPIC)]))

if MAP_TOGGLES.T17 in toggles:
    rules.append(Show([Class("Map"), MapTier(17), TierStyle(TIER.LEGENDARY)]))

rules.append(
    Hide(
        [
            MultiBaseType(
                [
                    "Orb of Transmutation",
                    "Orb of Augmentation",
                    "Orb of Alchemy",
                    "Orb of Chance",
                    "Orb of Binding",
                    "Armourer's Scrap",
                    "Blacksmith's Whetstone",
                    "Jeweller's Orb",
                    "Orb of Fusing",
                    "Instilling Orb",
                    "Enkindling Orb",
                    "Gemcutter's Prism",
                    "Orb of Unmaking",
                    "Orb of Scouring",
                    "Blessed Orb",
                    "Orb of Regret",
                    "Regal Orb",
                    "Divine Vessel",
                    "Offering to the Goddess",
                    "Forbidden Tome",
                ]
            )
        ]
    )
)
if CURRENCY_TOGGLES.TRANSMUTATION in toggles:
    rules.append(Show([BaseType("Orb of Transmutation"), TierStyle(TIER.RARE)]))

if CURRENCY_TOGGLES.AUGMENTATION in toggles:
    rules.append(Show([BaseType("Orb of Augmentation"), TierStyle(TIER.RARE)]))

if CURRENCY_TOGGLES.ALCHEMY in toggles:
    rules.append(Show([BaseType("Orb of Alchemy"), TierStyle(TIER.RARE)]))

if CURRENCY_TOGGLES.CHANCE in toggles:
    rules.append(Show([BaseType("Orb of Chance"), TierStyle(TIER.RARE)]))

if CURRENCY_TOGGLES.BINDING in toggles:
    rules.append(Show([BaseType("Orb of Binding"), TierStyle(TIER.EPIC)]))

if CURRENCY_TOGGLES.ARMOURERS_SCRAP in toggles:
    rules.append(Show([BaseType("Armourer's Scrap"), TierStyle(TIER.COMMON)]))

if CURRENCY_TOGGLES.WHETSTONE in toggles:
    rules.append(Show([BaseType("Blacksmith's Whetstone"), TierStyle(TIER.COMMON)]))

if CURRENCY_TOGGLES.JEWELLERS in toggles:
    rules.append(Show([BaseType("Jeweller's Orb"), TierStyle(TIER.COMMON)]))

if CURRENCY_TOGGLES.FUSING in toggles:
    rules.append(Show([BaseType("Orb of Fusing"), TierStyle(TIER.RARE)]))

if CURRENCY_TOGGLES.INSTILLING in toggles:
    rules.append(Show([BaseType("Instilling Orb"), TierStyle(TIER.EPIC)]))

if CURRENCY_TOGGLES.ENKINDLING in toggles:
    rules.append(Show([BaseType("Enkindling Orb"), TierStyle(TIER.RARE)]))

if CURRENCY_TOGGLES.GEMCUTTERS in toggles:
    rules.append(Show([BaseType("Gemcutter's Prism"), TierStyle(TIER.COMMON)]))

if CURRENCY_TOGGLES.UNMAKING in toggles:
    rules.append(Show([BaseType("Orb of Unmaking"), TierStyle(TIER.EPIC)]))

if CURRENCY_TOGGLES.SCOURING in toggles:
    rules.append(Show([BaseType("Orb of Scouring"), TierStyle(TIER.EPIC)]))

if CURRENCY_TOGGLES.BLESSED in toggles:
    rules.append(Show([BaseType("Blessed Orb"), TierStyle(TIER.COMMON)]))

if CURRENCY_TOGGLES.REGRET in toggles:
    rules.append(Show([BaseType("Orb of Regret"), TierStyle(TIER.EPIC)]))

if CURRENCY_TOGGLES.REGAL in toggles:
    rules.append(Show([BaseType("Regal Orb"), TierStyle(TIER.COMMON)]))

if CURRENCY_TOGGLES.DIVINE_VESSEL in toggles:
    rules.append(Show([BaseType("Divine Vessel"), TierStyle(TIER.EPIC)]))

if CURRENCY_TOGGLES.OFFERING_TO_THE_GODDESS in toggles:
    rules.append(Show([BaseType("Offering to the Goddess"), TierStyle(TIER.EPIC)]))

if CURRENCY_TOGGLES.FORBIDDEN_TOME in toggles:
    rules.append(Show([BaseType("Forbidden Tome"), TierStyle(TIER.COMMON)]))

rules.extend(
    [
        *card.rules,
        *currency.rules,
        *essence.rules,
        *gem.rules,
        *heist.rules,
        *scrolls.rules,
        *unique.rules,
        *flasks.rules,
        *spectral_throw.rules,
        *vendor.rules,
    ]
)

filter.generate(rules=rules, filter_name="main")

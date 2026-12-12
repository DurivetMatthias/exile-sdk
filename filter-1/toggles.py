from enum import StrEnum


class BODY_TOGGLES(StrEnum):
    ANY_ARMOUR = "any armour body"
    SIX_LINK = "six link"
    FATED_ARMOUR = "fated armour body"

    CLOAK_OF_FLAME = "cloak of flame"
    LIGHTNING_COIL = "lightning coil"


class BOOTS_TOGGLES(StrEnum):
    ANY_ARMOUR = "any armour boots"
    LEVIATHAN_85 = "leviathan greaves ilvl 85"
    LEVIATHAN_86 = "leviathan greaves ilvl 86"
    FATED_ARMOUR = "fated armour boots"


class GLOVES_TOGGLES(StrEnum):
    ANY_ARMOUR = "any armour gloves"
    LEVIATHAN_85 = "leviathan gauntlets ilvl 85"
    FATED_ARMOUR = "fated armour gloves"


class HELMET_TOGGLES(StrEnum):
    ANY_ARMOUR = "any armour helmet"
    GIANTSLAYER_85 = "giantslayer helmet ilvl 85"
    INFLUENCED = "influenced helmet"
    FATED_ARMOUR = "fated armour helmet"


class SCEPTRE_TOGGLES(StrEnum):
    ANY = "any sceptre"
    FATED = "any fated sceptre"
    T3 = "any T3 sceptre"
    T4 = "any T4 sceptre"
    T5 = "any T5 sceptre"
    VOID = "void sceptre"
    VOID_FATED = "fated void sceptre"
    VOID_85 = "void sceptre ilvl 85"


class SHIELD_TOGGLES(StrEnum):
    ANY_ARMOUR = "any armour shield"
    FATED_ARMOUR = "fated armour shield"
    COLOSSAL_85 = "colossal tower shield ilvl 85"
    INFLUENCED = "influenced shield"
    INFLUENCED_COLOSSAL = "influenced colossal shield"
    INFLUENCED_PINNACLE = "influenced pinnacle shield"


class RING_TOGGLES(StrEnum):
    RUBY = "ruby ring"
    AMETHYST = "amethyst ring"
    FATED_AMETHYST = "fated amethyst ring"
    AMETHYST_84 = "amethyst ring ilvl 84"

    KALANDRA = "kalandra's touch"


class BELT_TOGGLES(StrEnum):
    LEATHER = "leather belt"

    IMMORTAL_FLESH = "immortal flesh"
    MAGEBLOOD = "mageblood"
    HEADHUNTER = "headhunter"


class AMULET_TOGGLES(StrEnum):
    JADE = "jade amulet"
    LAPIS = "lapis amulet"
    TURQUOISE = "turquoise amulet"
    ONYX = "onyx amulet"
    FATED_TURQUOISE = "fated turquoise amulet"
    FATED_ONYX = "fated onyx amulet"
    TURQUOISE_84 = "turquoise amulet ilvl 84"
    ONYX_84 = "onyx amulet ilvl 84"
    TALISMAN = "any talisman"

    SIMPLEX = "simplex amulet"
    DESTINY_OF_DEFIANCE = "destiny of defiance"


class TIERED_TOGGLES(StrEnum):
    ARMOUR_T2 = "any t2 armour"
    ARMOUR_T3 = "any t3 armour"
    ARMOUR_T4 = "any t4 armour"
    ARMOUR_T5 = "any t5 armour"
    LEVIATHAN_GREAVES = "tiered leviathan greaves"
    LEVIATHAN_GAUNTLETS = "tiered leviathan gauntlets"


class FLASK_TOGGLES(StrEnum):
    DIVINE = "divine life flask"
    QUICKSILVER = "quicksilver flask"
    QUARTZ = "quartz flask"
    SILVER = "silver flask"
    GRANITE = "granite flask"
    QUICKSILVER_80 = "quicksilver flask ilvl 80"
    QUARTZ_80 = "quartz flask ilvl 80"
    SILVER_80 = "silver flask ilvl 80"
    GRANITE_80 = "granite flask ilvl 80"
    QUICKSILVER_85 = "quicksilver flask ilvl 85"
    QUARTZ_85 = "quartz flask ilvl 85"
    SILVER_85 = "silver flask ilvl 85"
    GRANITE_85 = "granite flask ilvl 85"


class JEWEL_TOGGLES(StrEnum):
    CRIMSON = "crimson"
    VIRIDIAN = "viridian"
    COBALT = "cobalt"
    FRACTURED = "fractured jewel"
    VEILED = "veiled jewel"
    SMALL_RESERVATION = "small cluster"
    SMALL_RESERVATION_3 = "small 3 nodes"
    MEDIUM_FIRE = "medium cluster"
    MEDIUM_FIRE_5 = "medium 5 nodes"
    LARGE_FIRE = "large cluster"
    LARGE_FIRE_8 = "large 8 nodes"
    CLUSTER_ANY = "any cluster jewel"


class MAP_TOGGLES(StrEnum):
    ANY = "any"
    T1 = "tier 1 maps"
    T14 = "tier 14 maps"
    T15 = "tier 15 maps"
    T16 = "tier 16 maps"
    T17 = "tier 17 maps"


class VENDOR_TOGGLES(StrEnum):
    AREA_LEVEL_1 = "area level 1"
    RARE_UNTIL_16 = "rare until area 16"
    SIX_LINK = "six link"
    GOLD_UNTIL_16 = "gold until area 16"
    GOLD_STACK_100 = "gold stack 100"
    GOLD_STACK_1000 = "gold stack 1000"
    RARE_WEAPONS = "rare weapons"
    RARE_BOOTS = "rare boots"
    RARE_EVASION = "rare evasion gear"
    RARE_JEWELRY = "rare jewelry"
    RGB = "triple color sockets"


class CURRENCY_TOGGLES(StrEnum):
    TRANSMUTATION = "orb of transmutation"
    AUGMENTATION = "orb of augmentation"
    ALCHEMY = "orb of alchemy"
    CHANCE = "orb of chance"
    ARMOURERS_SCRAP = "armourer's scrap"
    WHETSTONE = "blacksmith's whetstone"
    JEWELLERS = "jeweller's orb"
    FUSING = "orb of fusing"
    INSTILLING = "instilling orb"
    ENKINDLING = "enkindling orb"
    GEMCUTTERS = "gemcutter's prism"
    UNMAKING = "orb of unmaking"
    SCOURING = "orb of scouring"
    BLESSED = "blessed orb"
    REGRET = "orb of regret"
    REGAL = "regal orb"
    DIVINE_VESSEL = "divine vessel"
    OFFERING_TO_THE_GODDESS = "offering to the goddess"
    FORBIDDEN_TOME = "forbidden tome"


toggles = [
    # ===========
    # Body armour
    # ===========
    # BODY_TOGGLES.ANY_ARMOUR,
    # BODY_TOGGLES.FATED_ARMOUR,
    # BODY_TOGGLES.SIX_LINK,
    BODY_TOGGLES.CLOAK_OF_FLAME,
    BODY_TOGGLES.LIGHTNING_COIL,
    # =====
    # Boots
    # =====
    # BOOTS_TOGGLES.ANY_ARMOUR,
    # BOOTS_TOGGLES.FATED_ARMOUR,
    # BOOTS_TOGGLES.LEVIATHAN_85,
    BOOTS_TOGGLES.LEVIATHAN_86,
    # ======
    # Gloves
    # ======
    # GLOVES_TOGGLES.ANY_ARMOUR,
    # GLOVES_TOGGLES.FATED_ARMOUR,
    GLOVES_TOGGLES.LEVIATHAN_85,
    # ======
    # Helmet
    # ======
    # HELMET_TOGGLES.ANY_ARMOUR,
    # HELMET_TOGGLES.FATED_ARMOUR,
    # ======
    # Sceptre
    # ======
    # SCEPTRE_TOGGLES.ANY,
    # SCEPTRE_TOGGLES.VOID,
    SCEPTRE_TOGGLES.FATED,
    # SCEPTRE_TOGGLES.T3,
    # SCEPTRE_TOGGLES.T4,
    # SCEPTRE_TOGGLES.T5,
    SCEPTRE_TOGGLES.VOID_FATED,
    # SCEPTRE_TOGGLES.VOID_85,
    # ======
    # Shield
    # ======
    # SHIELD_TOGGLES.ANY_ARMOUR,
    # SHIELD_TOGGLES.INFLUENCED,
    # SHIELD_TOGGLES.FATED_ARMOUR,
    # SHIELD_TOGGLES.COLOSSAL_85,
    SHIELD_TOGGLES.INFLUENCED_COLOSSAL,
    SHIELD_TOGGLES.INFLUENCED_PINNACLE,
    # ====
    # Ring
    # ====
    # RING_TOGGLES.RUBY,
    # RING_TOGGLES.AMETHYST,
    # RING_TOGGLES.FATED_AMETHYST,
    # RING_TOGGLES.AMETHYST_84,
    RING_TOGGLES.KALANDRA,
    # ====
    # Belt
    # ====
    # BELT_TOGGLES.LEATHER,
    BELT_TOGGLES.IMMORTAL_FLESH,
    BELT_TOGGLES.MAGEBLOOD,
    BELT_TOGGLES.HEADHUNTER,
    # ======
    # Amulet
    # ======
    # AMULET_TOGGLES.JADE,
    # AMULET_TOGGLES.LAPIS,
    # AMULET_TOGGLES.TURQUOISE,
    # AMULET_TOGGLES.ONYX,
    AMULET_TOGGLES.FATED_TURQUOISE,
    AMULET_TOGGLES.FATED_ONYX,
    # AMULET_TOGGLES.TURQUOISE_84,
    # AMULET_TOGGLES.ONYX_84,
    # AMULET_TOGGLES.TALISMAN,
    AMULET_TOGGLES.SIMPLEX,
    AMULET_TOGGLES.DESTINY_OF_DEFIANCE,
    # =====
    # Flask
    # =====
    # FLASK_TOGGLES.DIVINE,
    # FLASK_TOGGLES.QUICKSILVER,
    # FLASK_TOGGLES.QUARTZ,
    # FLASK_TOGGLES.SILVER,
    # FLASK_TOGGLES.GRANITE,
    # FLASK_TOGGLES.QUICKSILVER_80,
    # FLASK_TOGGLES.QUARTZ_80,
    # FLASK_TOGGLES.SILVER_80,
    # FLASK_TOGGLES.GRANITE_80,
    FLASK_TOGGLES.QUICKSILVER_85,
    FLASK_TOGGLES.QUARTZ_85,
    FLASK_TOGGLES.SILVER_85,
    FLASK_TOGGLES.GRANITE_85,
    # =====
    # Jewel
    # =====
    # JEWEL_TOGGLES.CRIMSON,
    # JEWEL_TOGGLES.VIRIDIAN,
    # JEWEL_TOGGLES.COBALT,
    JEWEL_TOGGLES.FRACTURED,
    JEWEL_TOGGLES.VEILED,
    JEWEL_TOGGLES.SMALL_RESERVATION,
    JEWEL_TOGGLES.SMALL_RESERVATION_3,
    JEWEL_TOGGLES.MEDIUM_FIRE,
    JEWEL_TOGGLES.MEDIUM_FIRE_5,
    JEWEL_TOGGLES.LARGE_FIRE,
    JEWEL_TOGGLES.LARGE_FIRE_8,
    # JEWEL_TOGGLES.CLUSTER_ANY,
    # ===
    # Map
    # ===
    # MAP_TOGGLES.ANY,
    MAP_TOGGLES.T1,
    MAP_TOGGLES.T14,
    MAP_TOGGLES.T15,
    MAP_TOGGLES.T16,
    MAP_TOGGLES.T17,
    # ======
    # Vendor
    # ======
    VENDOR_TOGGLES.AREA_LEVEL_1,
    VENDOR_TOGGLES.RARE_UNTIL_16,
    # VENDOR_TOGGLES.SIX_LINK,
    # VENDOR_TOGGLES.RGB,
    VENDOR_TOGGLES.GOLD_UNTIL_16,
    VENDOR_TOGGLES.GOLD_STACK_100,
    VENDOR_TOGGLES.GOLD_STACK_1000,
    # VENDOR_TOGGLES.RARE_BOOTS,
    # VENDOR_TOGGLES.RARE_EVASION,
    # VENDOR_TOGGLES.RARE_WEAPONS,
    # VENDOR_TOGGLES.RARE_JEWELRY,
    # ========
    # Currency
    # ========
    # CURRENCY_TOGGLES.TRANSMUTATION,
    # CURRENCY_TOGGLES.AUGMENTATION,
    # CURRENCY_TOGGLES.ALCHEMY,
    CURRENCY_TOGGLES.CHANCE,
    # CURRENCY_TOGGLES.ARMOURERS_SCRAP,
    # CURRENCY_TOGGLES.WHETSTONE,
    # CURRENCY_TOGGLES.JEWELLERS,
    # CURRENCY_TOGGLES.FUSING,
    # CURRENCY_TOGGLES.INSTILLING,
    # CURRENCY_TOGGLES.ENKINDLING,
    # CURRENCY_TOGGLES.GEMCUTTERS,
    CURRENCY_TOGGLES.UNMAKING,
    CURRENCY_TOGGLES.SCOURING,
    # CURRENCY_TOGGLES.BLESSED,
    CURRENCY_TOGGLES.REGRET,
    # CURRENCY_TOGGLES.REGAL,
    # CURRENCY_TOGGLES.DIVINE_VESSEL,
    CURRENCY_TOGGLES.OFFERING_TO_THE_GODDESS,
    # CURRENCY_TOGGLES.FORBIDDEN_TOME,
    # ======
    # Tiered
    # ======
    # TIERED_TOGGLES.ARMOUR_T2,
    # TIERED_TOGGLES.ARMOUR_T3,
    # TIERED_TOGGLES.ARMOUR_T4,
    # TIERED_TOGGLES.ARMOUR_T5,
    TIERED_TOGGLES.LEVIATHAN_GREAVES,
    TIERED_TOGGLES.LEVIATHAN_GAUNTLETS,
]

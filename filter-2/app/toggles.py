from enum import StrEnum


class GEM_TOGGLES(StrEnum):
    ANY = "Any gem"
    SUPPORT_5 = "lvl 5 support gem"
    SKILL_16 = "lvl 16 skill gem"
    SKILL_17 = "lvl 17 skill gem"
    SKILL_18 = "lvl 18 skill gem"
    SKILL_19 = "lvl 19 skill gem"
    SKILL_20 = "lvl 20 skill gem"
    SPIRIT_16 = "lvl 16 spirit gem"
    SPIRIT_17 = "lvl 17 spirit gem"
    SPIRIT_18 = "lvl 18 spirit gem"
    SPIRIT_19 = "lvl 19 spirit gem"
    SPIRIT_20 = "lvl 20 spirit gem"


class CURRENCY_TOGGLES(StrEnum):
    SCROLL_OF_WISDOM = "Scroll of Wisdom"
    REGAL_SHARD = "Regal Shard"
    ARTIFICER = "Artificer's Orb"
    ARCANIST = "Arcanist's Etcher"
    ARMOURER = "Armourer's Scrap"
    BLACKSMITH = "Blacksmith's Whetstone"
    LESSER_JEWELLER = "Lesser Jeweller's Orb"
    GREATER_JEWELLER = "Greater Jeweller's Orb"


class JEWEL_TOGGLES(StrEnum):
    RUBY = "Ruby"
    SAPPHIRE = "Sapphire"
    EMERALD = "Emerald"


class CHARM_TOGGLES(StrEnum):
    ANY = "Any charm"
    ANTIDOTE = "Antidote Charm"
    T1_ANTIDOTE = "Antidote Charm with maximum Item Level"
    UNIQUE_ANTIDOTE = "Arakaali's Gift"
    DOUSING = "Dousing Charm"
    T1_DOUSING = "Dousing Charm with maximum Item Level"
    STAUNCHING = "Staunching Charm"
    T1_STAUNCHING = "Staunching Charm with maximum Item Level"
    THAWING = "Thawing Charm"
    T1_THAWING = "Thawing Charm with maximum Item Level"
    RITE_OF_PASSAGE = "Rite of Passage"


class FLASK_TOGGLES(StrEnum):
    ANY = "Any flask"
    ULTIMATE_LIFE = "Ultimate Life Flask"
    T1_ULTIMATE_LIFE = "Ultimate Life Flask with maximum Item Level"
    ULTIMATE_MANA = "Ultimate Mana Flask"
    T1_ULTIMATE_MANA = "Ultimate Mana Flask with maximum Item Level"
    LAVIAGNAS_SPIRITS = "Lavianga's Spirits"


class AMULET_TOGGLES(StrEnum):
    ANY = "Any amulet"
    GOOD_BASE = "Good base type"
    T1_GOOD_BASE = "Good base type with maximum Item Level"


class BELT_TOGGLES(StrEnum):
    ANY = "Any belt"
    FINE = "Fine Belt"
    T1_FINE = "Fine Belt with maximum Item Level"
    MAGEBLOOD = "Mageblood"
    HEADHUNTER = "Headhunter"


class RING_TOGGLES(StrEnum):
    ANY = "Any ring"
    RESISTANCE_BASE = "Bases with resistances"
    T1_RESISTANCE_BASE = "Bases with resistances with maximum Item Level"
    KALANDRAS_TOUCH = "Kalandra's Touch"
    TAMING_COMPONENTS = "The Taming"


class HELMET_TOGGLES(StrEnum):
    ANY = "any hemet"
    ANY_ARMOUR = "Any Armour helmet"
    ANY_ARMOUR_EVASION = "Any armour evasion helmet"
    IMPERIAL = "Imperial Helmet"
    T1_IMPERIAL = "Imperial Helmet with maximum Item Level"
    ANY_EVASION = "Any Evasion base"
    FREEBOOTER = "Freebooter Cap"
    T1_FREEBOOTER = "Freebooter Cap with maximum Item Level"
    CONSTRICTING_COMMAND = "Constricting Command"


class GLOVES_TOGGLES(StrEnum):
    ANY = "any gloves"
    ANY_ARMOUR = "Any Armour gloves"
    ANY_ARMOUR_EVASION = "Any armour evasion gloves"
    MASSIVE = "Massive Mitts"
    T1_MASSIVE = "Massive Mitts with maximum Item Level"
    ANY_EVASION = "Any Evasion base"
    POLISHED = "Polished Bracers"
    T1_POLISHED = "Polished Bracers with maximum Item Level"


class BOOTS_TOGGLES(StrEnum):
    ANY = "any boots"
    ANY_ARMOUR = "Any Armour boots"
    ANY_ARMOUR_EVASION = "Any armour evasion boots"
    TASALIAN = "Tasalian Greaves"
    T1_TASALIAN = "Tasalian Greaves with maximum Item Level"
    ANY_EVASION = "Any Evasion base"
    DRAKESKIN = "Drakeskin Boots"
    T1_DRAKESKIN = "Drakeskin Boots with maximum Item Level"


class BODY_TOGGLES(StrEnum):
    ANY = "any body"
    ANY_ARMOUR = "Any Armour base"
    ANY_ARMOUR_EVASION = "Any armour evasion base"
    SOLDIER = "Soldier Cuirass"
    T1_SOLDIER = "Soldier Cuirass with maximum Item Level"
    ANY_EVASION = "Any Evasion base"
    CORSAIR = "Corsair Coat"
    T1_CORSAIR = "Corsair Coat with maximum Item Level"
    BRASS_DOME = "Brass Dome"


class MACE_TOGGLES(StrEnum):
    ANY_ONE_HAND = "Any one hand mace"
    ANY_TWO_HAND = "Any two hand mace"
    DAZE = "Fortified or Structured"
    T1_DAZE = "Fortified or Structured and T1 Melee Levels"


class SHIELD_TOGGLES(StrEnum):
    ANY = "Any shield"
    TAWHOAN = "Tawhoan Tower Shield"
    T1_TAWHOAN = "Tawhoan Tower Shield with maximum Item Level"


class BOW_TOGGLES(StrEnum):
    ANY = "Any bow"
    OBLITERATOR = "Obliterator Bow"
    T1_OBLITERATOR = "Obliterator Bow with maximum Item Level"


class QUIVER_TOGGLES(StrEnum):
    ANY = "Any quiver"
    VISCERAL = "Visceral Quiver"
    T1_VISCERAL = "Visceral Quiver with maximum Item Level"


class QUARTERSTAFF_TOGGLES(StrEnum):
    ANY = "Any quarterstaff"


class SWORD_TOGGLES(StrEnum):
    ANY_ONE_HAND = "Any one hand sword"
    ANY_TWO_HAND = "Any two hand sword"


class DAGGER_TOGGLES(StrEnum):
    ANY = "Any dagger"


class SPEAR_TOGGLES(StrEnum):
    ANY = "Any spear"


class BUCKLER_TOGGLES(StrEnum):
    ANY = "Any buckler"


class STAVES_TOGGLES(StrEnum):
    ANY = "Any staff"


class WANDS_TOGGLES(StrEnum):
    ANY = "Any wand"


class OTHER_TOGGLES(StrEnum):
    SEKHEMA = "trial of sekhema key"
    CHAOS = "trial of chaos key"
    GREATER_RUNE = "good greater runes"
    UNIQUES = "Any unique"


class VENDOR_TOGGLES(StrEnum):
    ACT_1_RARE = "act 1 rares"
    ACT_2_RARE = "act 2 rares"
    ACT_3_RARE = "act 3 rares"
    ACT_4_RARE = "act 4 rares"
    ACT_5_RARE = "act 5 rares"
    ACT_6_RARE = "act 6 rares"


toggles = [
    # Other
    OTHER_TOGGLES.SEKHEMA,
    OTHER_TOGGLES.CHAOS,
    OTHER_TOGGLES.GREATER_RUNE,
    OTHER_TOGGLES.UNIQUES,
    # Gem
    GEM_TOGGLES.ANY,
    GEM_TOGGLES.SUPPORT_5,
    GEM_TOGGLES.SKILL_16,
    GEM_TOGGLES.SKILL_17,
    GEM_TOGGLES.SKILL_18,
    GEM_TOGGLES.SKILL_19,
    GEM_TOGGLES.SKILL_20,
    GEM_TOGGLES.SPIRIT_16,
    GEM_TOGGLES.SPIRIT_17,
    GEM_TOGGLES.SPIRIT_18,
    GEM_TOGGLES.SPIRIT_19,
    GEM_TOGGLES.SPIRIT_20,
    # Currency
    CURRENCY_TOGGLES.SCROLL_OF_WISDOM,
    CURRENCY_TOGGLES.REGAL_SHARD,
    CURRENCY_TOGGLES.ARTIFICER,
    # CURRENCY_TOGGLES.ARCANIST,
    CURRENCY_TOGGLES.ARMOURER,
    CURRENCY_TOGGLES.BLACKSMITH,
    CURRENCY_TOGGLES.LESSER_JEWELLER,
    CURRENCY_TOGGLES.GREATER_JEWELLER,
    # Jewel
    JEWEL_TOGGLES.RUBY,
    JEWEL_TOGGLES.SAPPHIRE,
    JEWEL_TOGGLES.EMERALD,
    # Charm
    CHARM_TOGGLES.ANY,
    CHARM_TOGGLES.ANTIDOTE,
    CHARM_TOGGLES.DOUSING,
    CHARM_TOGGLES.STAUNCHING,
    CHARM_TOGGLES.THAWING,
    CHARM_TOGGLES.T1_ANTIDOTE,
    CHARM_TOGGLES.T1_DOUSING,
    CHARM_TOGGLES.T1_STAUNCHING,
    CHARM_TOGGLES.T1_THAWING,
    CHARM_TOGGLES.UNIQUE_ANTIDOTE,
    CHARM_TOGGLES.RITE_OF_PASSAGE,
    # Flask
    FLASK_TOGGLES.ANY,
    FLASK_TOGGLES.ULTIMATE_LIFE,
    FLASK_TOGGLES.T1_ULTIMATE_LIFE,
    FLASK_TOGGLES.ULTIMATE_MANA,
    FLASK_TOGGLES.T1_ULTIMATE_MANA,
    FLASK_TOGGLES.LAVIAGNAS_SPIRITS,
    # Amulet
    AMULET_TOGGLES.ANY,
    AMULET_TOGGLES.GOOD_BASE,
    AMULET_TOGGLES.T1_GOOD_BASE,
    # Belt
    BELT_TOGGLES.ANY,
    BELT_TOGGLES.FINE,
    BELT_TOGGLES.T1_FINE,
    BELT_TOGGLES.MAGEBLOOD,
    BELT_TOGGLES.HEADHUNTER,
    # Ring
    RING_TOGGLES.ANY,
    RING_TOGGLES.RESISTANCE_BASE,
    RING_TOGGLES.T1_RESISTANCE_BASE,
    RING_TOGGLES.KALANDRAS_TOUCH,
    RING_TOGGLES.TAMING_COMPONENTS,
    # Gear
    HELMET_TOGGLES.ANY_ARMOUR,
    HELMET_TOGGLES.ANY_ARMOUR_EVASION,
    HELMET_TOGGLES.CONSTRICTING_COMMAND,
    GLOVES_TOGGLES.ANY_ARMOUR,
    GLOVES_TOGGLES.ANY_ARMOUR_EVASION,
    BOOTS_TOGGLES.ANY_ARMOUR,
    BOOTS_TOGGLES.ANY_ARMOUR_EVASION,
    BODY_TOGGLES.ANY_ARMOUR,
    BODY_TOGGLES.ANY_ARMOUR_EVASION,
    BODY_TOGGLES.BRASS_DOME,
    # Weapons
    SWORD_TOGGLES.ANY_ONE_HAND,
    QUARTERSTAFF_TOGGLES.ANY,
    # Vendor
    VENDOR_TOGGLES.ACT_1_RARE,
    VENDOR_TOGGLES.ACT_2_RARE,
    VENDOR_TOGGLES.ACT_3_RARE,
    VENDOR_TOGGLES.ACT_4_RARE,
    VENDOR_TOGGLES.ACT_5_RARE,
    VENDOR_TOGGLES.ACT_6_RARE,
]

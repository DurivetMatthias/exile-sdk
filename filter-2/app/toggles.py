from enum import StrEnum


class GEM_TOGGLES(StrEnum):
    ANY = "Any gem"
    SUPPORT = "Any support gem"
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
    STONE = "Stone Charm"
    T1_STONE = "Stone Charm with maximum Item Level"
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


# TODO: simplify early campaign rules
class GEAR_TOGGLES(StrEnum):
    ANY_ARMOUR = "Any armour gear"


class HELMET_TOGGLES(StrEnum):
    ANY = "any hemet"
    ANY_ARMOUR = "Any Armour helmet"
    CONSTRICTING_COMMAND = "Constricting Command"


class GLOVES_TOGGLES(StrEnum):
    ANY = "any gloves"
    ANY_ARMOUR = "Any Armour gloves"
    VAAL = "Vaal Mitts"
    MASSIVE = "Massive Mitts"
    T1 = "Good gloves with maximum item level"


class BOOTS_TOGGLES(StrEnum):
    ANY = "any boots"
    ANY_ARMOUR = "Any armour boots"
    VAAL = "Vaal Greaves"
    TASALIAN = "Tasalian Greaves"
    T1 = "Good boots with maximum item level"


class BODY_TOGGLES(StrEnum):
    ANY = "any body"
    ANY_ARMOUR = "Any Armour base"
    BRASS_DOME = "Brass Dome"
    T1 = "Good body with maximum item level"


class SWORD_TOGGLES(StrEnum):
    ANY_ONE_HAND = "Any one hand sword"
    ANY_TWO_HAND = "Any two hand sword"
    GREATSWORD = "Any Greatsword"
    GREENTUSK = "Unique one hand sword greentusk"
    T1_TWO_HAND = "Any ilvl 82 two handed sword"


class OTHER_TOGGLES(StrEnum):
    SEKHEMA = "trial of sekhema key"
    CHAOS = "trial of chaos key"
    UNIQUES = "Any unique"


class VENDOR_TOGGLES(StrEnum):
    ACT_1_RARE = "act 1 rares"
    ACT_2_RARE = "act 2 rares"
    ACT_3_RARE = "act 3 rares"
    ACT_4_RARE = "act 4 rares"
    ACT_5_RARE = "act 5 rares"
    ACT_6_RARE = "act 6 rares"


# TODO: make a UI to configure these things
# Visit the UI from the other computer

# TODO: Allow users to save sets of configurations
# eg. campaign preset, shield wall, swords, ...

# TODO: translate the core logic to javascript?
# Then a React app can allow quick editing
# And json files will serve as persistent profiles

toggles = [
    # Other
    OTHER_TOGGLES.CHAOS,
    OTHER_TOGGLES.SEKHEMA,
    # OTHER_TOGGLES.UNIQUES,
    # Gem
    GEM_TOGGLES.SUPPORT,
    GEM_TOGGLES.SKILL_19,
    GEM_TOGGLES.SKILL_20,
    # GEM_TOGGLES.SPIRIT_16,
    # GEM_TOGGLES.SPIRIT_17,
    # GEM_TOGGLES.SPIRIT_18,
    GEM_TOGGLES.SPIRIT_19,
    GEM_TOGGLES.SPIRIT_20,
    # Currency
    CURRENCY_TOGGLES.ARTIFICER,
    CURRENCY_TOGGLES.ARMOURER,
    CURRENCY_TOGGLES.BLACKSMITH,
    # Jewel
    JEWEL_TOGGLES.RUBY,
    JEWEL_TOGGLES.EMERALD,
    # Charm
    CHARM_TOGGLES.T1_STONE,
    CHARM_TOGGLES.T1_DOUSING,
    CHARM_TOGGLES.T1_THAWING,
    CHARM_TOGGLES.T1_ANTIDOTE,
    CHARM_TOGGLES.T1_STAUNCHING,
    # CHARM_TOGGLES.UNIQUE_ANTIDOTE,
    CHARM_TOGGLES.RITE_OF_PASSAGE,
    # Flask
    FLASK_TOGGLES.T1_ULTIMATE_LIFE,
    FLASK_TOGGLES.T1_ULTIMATE_MANA,
    FLASK_TOGGLES.LAVIAGNAS_SPIRITS,
    # Amulet
    AMULET_TOGGLES.T1_GOOD_BASE,
    # Belt
    BELT_TOGGLES.T1_FINE,
    BELT_TOGGLES.MAGEBLOOD,
    BELT_TOGGLES.HEADHUNTER,
    # Ring
    RING_TOGGLES.KALANDRAS_TOUCH,
    RING_TOGGLES.TAMING_COMPONENTS,
    RING_TOGGLES.T1_RESISTANCE_BASE,
    # Gear
    # BODY_TOGGLES.T1,
    BOOTS_TOGGLES.T1,
    GLOVES_TOGGLES.T1,
    BODY_TOGGLES.BRASS_DOME,
    HELMET_TOGGLES.CONSTRICTING_COMMAND,
    # Weapons
    SWORD_TOGGLES.GREENTUSK,
    SWORD_TOGGLES.T1_TWO_HAND,
    # Vendor
    VENDOR_TOGGLES.ACT_1_RARE,
    VENDOR_TOGGLES.ACT_2_RARE,
    VENDOR_TOGGLES.ACT_3_RARE,
]

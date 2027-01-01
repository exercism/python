"""Example flavor recipes and stock used by the stand tests."""

RECIPES = [
    {
        "name": "Brown Crunch",
        "note": "The crunch is inexpensive. Its origin remains a closely guarded secret.",
        "ingredients": {"cream": 1, "sugar": 1, "crumbs": 1},
        "preparation_cost": 0,
    },
    {
        "name": "Silence Cherry",
        "note": "Soundproofing the cherries accounts for most of the preparation cost.",
        "ingredients": {"cream": 1, "cherries": 2},
        "preparation_cost": 9,
    },
    {
        "name": "Pumpkin Trash Break",
        "note": "The artisanal trash-sourcing budget is getting out of hand.",
        "ingredients": {"pumpkin": 2, "trash": 7, "cream": 1},
        "preparation_cost": 0,
    },
    {
        "name": "Mango Cats",
        "note": "Includes specialist cat-herding fees.",
        "ingredients": {"mangoes": 2, "cream": 1, "cats": 10},
        "preparation_cost": 5,
    },
    {
        "name": "Strawberry Cream Disease",
        "note": "The ingredients are cheap. The stand is awaiting an inspection.",
        "ingredients": {"strawberries": 1, "cream": 0},
        "preparation_cost": 0,
    },
    {
        "name": "Goat Cookie",
        "note": "The goats volunteered. Getting them to leave is a separate problem.",
        "ingredients": {"goats": 0, "cookies": 0},
        "preparation_cost": 0,
    },
    {
        "name": "Cherry Chai",
        "note": "A reassuringly ordinary production process.",
        "ingredients": {"cherries": 2, "tea": 2, "cream": 1},
        "preparation_cost": 2,
    },
]
AVAILABLE_INGREDIENTS = {
    "cream",
    "sugar",
    "crumbs",
    "cherries",
    "pumpkin",
    "trash",
    "mangoes",
    "strawberries",
    "cookies",
    "tea",
}
LABEL_CASES = [
    ([";; pepper orbit ~"], ["Pepper Orbit"]),
    (
        ["quiet pickle", "~~COPPER CUSTARD", "quiet pickle;", "-"],
        ["Quiet Pickle", "Copper Custard"],
    ),
    (
        [
            "velvet thunder",
            "...",
            "pepper orbit",
            "VELVET THUNDER",
            "mild comet",
            "new-moon",
            ";",
            "mild comet",
            "  copper custard  ",
        ],
        ["Velvet Thunder", "Pepper Orbit", "Mild Comet", "New-Moon", "Copper Custard"],
    ),
    (
        ["!pepper orbit!", "_quiet pickle_", "~!PEPPER ORBIT!~", "_QUIET PICKLE_"],
        ["!Pepper Orbit!", "_Quiet Pickle_"],
    ),
    (
        [
            "~~mango~cats;;",
            "..brown.crunch--",
            "-goat;cookie~",
            "--lemon-oreo..",
            "   ",
        ],
        ["Mango~Cats", "Brown.Crunch", "Goat;Cookie", "Lemon-Oreo"],
    ),
]
STOCK_CASES = [
    (
        [{"name": "Quiet Pickle", "ingredients": {"pickle": 0}, "preparation_cost": 0}],
        {"dill"},
        {"ready": [], "missing": {"Quiet Pickle": {"pickle"}}},
    ),
    (
        [
            {
                "name": "Pepper Orbit",
                "ingredients": {"pepper": 3},
                "preparation_cost": 0,
            },
            {
                "name": "Copper Custard",
                "ingredients": {"cream": 2},
                "preparation_cost": 0,
            },
            {"name": "New-Moon", "ingredients": {}, "preparation_cost": 0},
            {
                "name": "Velvet Thunder",
                "ingredients": {"cocoa": 2},
                "preparation_cost": 0,
            },
        ],
        {"pepper", "cream", "cocoa"},
        {
            "ready": ["Pepper Orbit", "Copper Custard", "New-Moon", "Velvet Thunder"],
            "missing": {},
        },
    ),
    (
        [
            {"name": "Apple Fog", "ingredients": {"apple": 1}, "preparation_cost": 0},
            {
                "name": "Quiet Pickle",
                "ingredients": {"pickle": 0, "dill": 1},
                "preparation_cost": 0,
            },
            {
                "name": "Copper Custard",
                "ingredients": {"cream": 4},
                "preparation_cost": 0,
            },
            {
                "name": "Pepper Orbit",
                "ingredients": {"pepper": 7},
                "preparation_cost": 0,
            },
            {
                "name": "Velvet Thunder",
                "ingredients": {"cocoa": 1},
                "preparation_cost": 0,
            },
            {"name": "Lunar Mint", "ingredients": {"mint": 2}, "preparation_cost": 0},
            {"name": "Pear Parade", "ingredients": {"pear": 3}, "preparation_cost": 0},
            {"name": "Toast Ghost", "ingredients": {"bread": 1}, "preparation_cost": 0},
        ],
        {"apple", "cream", "mint", "bread"},
        {
            "ready": ["Apple Fog", "Copper Custard", "Lunar Mint", "Toast Ghost"],
            "missing": {
                "Quiet Pickle": {"pickle", "dill"},
                "Pepper Orbit": {"pepper"},
                "Velvet Thunder": {"cocoa"},
                "Pear Parade": {"pear"},
            },
        },
    ),
    (
        [
            {
                "name": "Saffron Static",
                "ingredients": {"saffron": 0, "cream": 3},
                "preparation_cost": 1,
            },
            {
                "name": "Lavender Hush",
                "ingredients": {"lavender": 2, "sugar": 1},
                "preparation_cost": 0,
            },
            {
                "name": "Sesame Sunrise",
                "ingredients": {"sesame": 2, "cream": 1},
                "preparation_cost": 4,
            },
        ],
        {"sesame", "cream"},
        {
            "ready": ["Sesame Sunrise"],
            "missing": {
                "Saffron Static": {"saffron"},
                "Lavender Hush": {"sugar", "lavender"},
            },
        },
    ),
    (
        [
            {
                "name": "Maple Mystery",
                "ingredients": {"maple": 3},
                "preparation_cost": 0,
            },
            {
                "name": "Dill Eclipse",
                "ingredients": {"dill": 0, "cream": 1},
                "preparation_cost": 2,
            },
            {
                "name": "Miso Meteor",
                "ingredients": {"miso": 2, "cream": 1},
                "preparation_cost": 1,
            },
        ],
        {"cherries", "cream"},
        {
            "ready": [],
            "missing": {
                "Maple Mystery": {"maple"},
                "Dill Eclipse": {"dill"},
                "Miso Meteor": {"miso"},
            },
        },
    ),
]
SHORTLIST_CASES = [
    (
        [
            {
                "name": "Copper Custard",
                "ingredients": {"cream": 6},
                "preparation_cost": 3,
            }
        ],
        9,
        [("Copper Custard", 0)],
    ),
    (
        [
            {"name": "Apple Fog", "ingredients": {"apple": 2}, "preparation_cost": 0},
            {"name": "Toast Ghost", "ingredients": {"bread": 0}, "preparation_cost": 0},
            {"name": "Lunar Mint", "ingredients": {"mint": 3}, "preparation_cost": 1},
            {
                "name": "Quiet Pickle",
                "ingredients": {"pickle": 1},
                "preparation_cost": 1,
            },
        ],
        3,
        [("Apple Fog", 1), ("Toast Ghost", 3), ("Quiet Pickle", 1)],
    ),
    (
        [
            {"name": "Pear Parade", "ingredients": {"pear": 20}, "preparation_cost": 6},
            {"name": "Lunar Mint", "ingredients": {"mint": 20}, "preparation_cost": 5},
            {"name": "Toast Ghost", "ingredients": {"bread": 0}, "preparation_cost": 0},
            {
                "name": "Copper Custard",
                "ingredients": {"cream": 10},
                "preparation_cost": 2,
            },
            {
                "name": "Pepper Orbit",
                "ingredients": {"pepper": 90},
                "preparation_cost": 0,
            },
            {"name": "Apple Fog", "ingredients": {"apple": 2}, "preparation_cost": 0},
            {"name": "New-Moon", "ingredients": {}, "preparation_cost": 25},
            {
                "name": "Velvet Thunder",
                "ingredients": {"cocoa": 8},
                "preparation_cost": 0,
            },
            {
                "name": "Quiet Pickle",
                "ingredients": {"pickle": 25},
                "preparation_cost": 1,
            },
        ],
        25,
        [
            ("Lunar Mint", 0),
            ("Toast Ghost", 25),
            ("Copper Custard", 13),
            ("Apple Fog", 23),
            ("New-Moon", 0),
            ("Velvet Thunder", 17),
        ],
    ),
]
SUPPLIER_CASES = [
    (
        "mint",
        [
            {"name": "Orchard One", "prices": {"pear": 2}},
            {"name": "Herb Hut", "prices": {"mint": None}},
            {"name": "Leaf Ledger", "prices": {"mint": 14}},
        ],
        ("Leaf Ledger", 14),
    ),
    (
        "cream",
        [
            {"name": "Early Dairy", "prices": {"cream": 11}},
            {"name": "Farm Two", "prices": {"cream": 8}},
            {"name": "Farm Three", "prices": {"cream": 3}},
        ],
        ("Early Dairy", 11),
    ),
    (
        "pepper",
        [
            {"name": "North", "prices": {}},
            {"name": "East", "prices": {"pepper": None}},
            {"name": "South", "prices": {"salt": 0}},
            {"name": "West", "prices": {"pepper": None}},
            {"name": "Central", "prices": {"pepper": 0}},
            {"name": "Far Away", "prices": {"pepper": 4}},
        ],
        ("Central", 0),
    ),
]
ORDER_CASES = [
    (
        [
            {"flavor": "Copper Custard", "scoops": 12, "cancelled": False},
            {"flavor": "Copper Custard", "scoops": 5, "cancelled": False},
        ],
        {"Copper Custard": 17},
    ),
    (
        [
            {"flavor": "Pepper Orbit", "scoops": 50, "cancelled": True},
            {"flavor": "Apple Fog", "scoops": 40, "cancelled": True},
            {"flavor": "Lunar Mint", "scoops": 7, "cancelled": False},
            {"flavor": "Toast Ghost", "scoops": 2, "cancelled": False},
            {"flavor": "Lunar Mint", "scoops": 9, "cancelled": False},
            {"flavor": "Copper Custard", "scoops": 60, "cancelled": True},
        ],
        {"Lunar Mint": 16, "Toast Ghost": 2},
    ),
    (
        [
            {"flavor": "Pear Parade", "scoops": 1, "cancelled": False},
            {"flavor": "Pepper Orbit", "scoops": 4, "cancelled": False},
            {"flavor": "New-Moon", "scoops": 100, "cancelled": True},
            {"flavor": "Apple Fog", "scoops": 8, "cancelled": False},
            {"flavor": "Quiet Pickle", "scoops": 6, "cancelled": False},
            {"flavor": "Pear Parade", "scoops": 3, "cancelled": False},
            {"flavor": "Pepper Orbit", "scoops": 9, "cancelled": True},
            {"flavor": "Copper Custard", "scoops": 2, "cancelled": False},
            {"flavor": "Quiet Pickle", "scoops": 5, "cancelled": False},
            {"flavor": "Apple Fog", "scoops": 10, "cancelled": False},
        ],
        {
            "Pear Parade": 4,
            "Pepper Orbit": 4,
            "Apple Fog": 18,
            "Quiet Pickle": 11,
            "Copper Custard": 2,
        },
    ),
]

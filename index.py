import random

dwarf_first_names = [
"Borin",
"Thrain",
"Durgan",
"Korin",
"Baldrik"
]

dwarf_clan_names = [
"Ironfist",
"Stonebeard",
"Goldhammer",
"Bronzeblood",
"Deepdelver"
]

first_name = random.choice(dwarf_first_names)
clan_name = random.choice(dwarf_clan_names)

print(first_name, clan_name)

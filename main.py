import numpy as np
import faker

from collections import OrderedDict
from typing import List

from faker.providers import DynamicProvider
from faker.providers import BaseProvider

rng = np.random.default_rng()

arr_attributes = rng.integers(3, 18, size=6, endpoint=True)

attributes_list = ["Strength", "Intelligence", "Dexterity", "Constitution", "Wisdom", "Charisma"]

species = DynamicProvider(
    provider_name = "dnd_species",
    elements = ["Human", "Elf", "Dwarf", "Half-Elf", "Half-Orc", "Gnome", "Halfling", "Aasimaar", "Tiefling", "Giant"]
)

classes = DynamicProvider(
    provider_name = "dnd_classes",
    elements = ["Fighter", "Cleric", "Wizard", "Ranger", "Warlock", "Rouge", "Bard", "Beserker", "Druid", "Shaman", "Paladin", "Monk", "Sorcerer"]
)


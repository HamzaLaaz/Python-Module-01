"""
A garden management system with plant inheritance hierarchy.

This module defines a base Plant class and specialized subclasses
for Flowers, Trees, and Vegetables with their unique attributes.
"""


class Plant:
    """Base class representing a generic plant."""
    def __init__(self, name, height, age):
        self.name = name
        self.height = height
        self.age = age


class Flower(Plant):
    """Represents a flowering plant with color attribute."""
    def __init__(self, name, height, age, color):
        super().__init__(name, height, age)
        self.color = color

    def info(self):
        """Return formatted flower information."""
        return (
            f"{self.name} (Flower): {self.height}cm, {self.age}"
            f" days, {self.color} color"
            )

    def bloom(self):
        """Display a blooming message."""
        print(f"{self.name} is blooming beautifully!")


class Tree(Plant):
    """Represents a tree with trunk diameter attribute."""
    def __init__(self, name, height, age, trunk_diameter):
        super().__init__(name, height, age)
        self.trunk_diameter = trunk_diameter

    def info(self):
        """Return formatted tree information."""
        return (
            f"{self.name} (Tree): {self.height}cm, {self.age} days, "
            f"{self.trunk_diameter}cm diameter"
            )

    def produce_shade(self):
        """Calculate and display shade coverage."""
        shade = self.trunk_diameter * 1.56
        print(f"{self.name} provides {int(shade)} square meters of shade")


class Vegetable(Plant):
    """Represents a vegetable with harvest and nutrition info."""
    def __init__(self, name, height, age, harvest_season, nutritional_value):
        super().__init__(name, height, age)
        self.harvest_season = harvest_season
        self.nutritional_value = nutritional_value

    def info(self):
        """Return formatted vegetable information."""
        return (
            f"{self.name} (Vegetable): {self.height}cm, {self.age} days, "
            f"{self.harvest_season} harvest"
            )

    def nutrition(self):
        """Display nutritional information."""
        print(f"{self.name} is rich in {self.nutritional_value}")


print("=== Garden Plant Types ===\n")

rose = Flower("Rose", 25, 30, "red")
oak = Tree("Oak", 500, 1825, 50)
tomato = Vegetable("Tomato", 80, 90, "summer", "vitamin C")

print(rose.info())
rose.bloom()

print()

print(oak.info())
oak.produce_shade()

print()

print(tomato.info())
tomato.nutrition()

"""
A plant factory system for creating and tracking multiple plants.

This module defines a Plant class and demonstrates batch creation
of plant objects from a list of plant data.
"""


class Plant:
    """Represents a plant with name, height, and age attributes."""

    def __init__(self, name, height, age):
        self.name = name
        self.height = height
        self.age = age

    def get_info(self):
        """Print the plant's creation information."""
        print(f"Created: {self.name} ({self.height}cm, {self.age} days)")


print("=== Plant Factory Output ===")
rose = Plant("Rose", 25, 30)
rose.get_info()
oak = Plant("Oak", 200, 365)
oak.get_info()
castus = Plant("Cactus", 5, 90)
castus.get_info()
sunflower = Plant("Sunflower", 80, 45)
sunflower.get_info()
fern = Plant("Fern", 15, 120)
fern.get_info()
print("\nTotal plants created: 5")

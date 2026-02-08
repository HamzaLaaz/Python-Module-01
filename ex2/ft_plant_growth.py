"""
A simple plant growth tracking system.

This module defines a Plant class that can track plant growth
over time and display plant information.
"""


class Plant:
    """Represents a plant with name, height, and age attributes."""

    def __init__(self, name, height, age):
        """
        Initialize a Plant object.

        Args:
            name (str): The name of the plant
            height (int): The height of the plant in centimeters
            age (int): The age of the plant in days
        """
        self.name = name
        self.height = height
        self.age = age

    def grow(self):
        """Increase the plant's height by 1."""
        self.height += 1

    def age_up(self):
        """Increase the plant's age by 1."""
        self.age += 1

    def get_info(self):
        """Print the plant's current information."""
        print(f"{self.name}: {self.height}cm, {self.age} days old")


if __name__ == "__main__":
    plant1 = Plant("Rose", 25, 30)
    print("=== Day 1 ===")
    plant1.get_info()
    i = 0
    while i < 6:
        plant1.grow()
        plant1.age_up()
        i += 1
    print("=== Day 7 ===")
    plant1.get_info()
    print(f"Growth this week: +{i}cm")

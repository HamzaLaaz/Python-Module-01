"""
A secure plant management system with data validation.

This module defines a SecurePlant class that uses encapsulation
to protect plant data and validate inputs.
"""


class SecurePlant:
    """Represents a plant with private attributes and validation."""

    def __init__(self, name):
        """
        Initialize a SecurePlant object.

        Args:
            name (str): The name of the plant
        """
        self.name = name
        self.__height = 0
        self.__age = 0

    def get_height(self):
        """Return the plant's height."""
        return self.__height

    def get_age(self):
        """Return the plant's age."""
        return self.__age

    def set_height(self, height):
        """
        Set the plant's height with validation.

        Args:
            height (int): The height in centimeters
        """
        if height < 0:
            print(f"Invalid operation attempted: height {height}cm [REJECTED]")
            print("Security: Negative height rejected\n")
        else:
            self.__height = height
            print(f"Height updated: {height}cm [OK]")

    def set_age(self, age):
        """
        Set the plant's age with validation.

        Args:
            age (int): The age in days
        """
        if age < 0:
            print(f"Invalid operation attempted: age {age} days [REJECTED]")
            print("Security: Negative age rejected\n")
        else:
            self.__age = age
            print(f"Age updated: {age} days [OK]\n")

    def get_info(self):
        """Return formatted plant information."""
        return f"{self.name} ({self.__height}cm, {self.__age} days)"


print("=== Garden Security System ===")
plant = SecurePlant("Rose")
print(f"Plant created: {plant.name}")
plant.set_height(25)
plant.set_age(30)
plant.set_height(-5)
print("Current plant:", plant.get_info())

class SecurePlant:
    def __init__(self, name):
        self._name = name
        self._height = 0
        self._age = 0

    def get_height(self):
        return self._height

    def get_age(self):
        return self._age

    def set_height(self, height):
        if height < 0:
            print(f"Invalid operation attempted: height {height}cm [REJECTED]")
            print("Security: Negative height rejected\n")
        else:
            self._height = height
            print(f"Height updated: {height}cm [OK]")

    def set_age(self, age):
        if age < 0:
            print(f"Invalid operation attempted: age {age} days [REJECTED]")
            print("Security: Negative age rejected\n")
        else:
            self._age = age
            print(f"Age updated: {age} days [OK]\n")

    def get_info(self):
        return f"{self._name} ({self._height}cm, {self._age} days)"


print("=== Garden Security System ===")
plant = SecurePlant("Rose")
print(f"Plant created: {plant._name}")
plant.set_height(25)
plant.set_age(30)
plant.set_height(-5)
print("Current plant:", plant.get_info())

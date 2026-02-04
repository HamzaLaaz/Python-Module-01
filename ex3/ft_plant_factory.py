class Plant:
    def __init__(self, name, height, age):
        self.name = name
        self.height = height
        self.age = age

    def get_info(self):
        print(f"Created: {self.name} ({self.height}cm, {self.age} days)")


plants = [
    ("Rose", 25, 30), ("Oak", 200, 365), ("Cactus", 5, 90),
    ("Sunflower", 80, 45), ("Fern", 15, 120)
    ]
i = 0
print("=== Plant Factory Output ===")
for name, height, age in plants:
    plant = Plant(name, height, age)
    i += 1
    plant.get_info()
print(f"\nTotal plants created: {i}")

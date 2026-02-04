class Plant:
    def __init__(self, name, height, age):
        self.name = name
        self.height = height
        self.age = age

    def grow(self):
        self.height += 1
        self.age += 1

    def get_info(self):
        print(f"{self.name}: {self.height}cm, {self.age} days old")


plant1 = Plant("Rose", 25, 30)
print("=== Day 1 ===")
plant1.get_info()
i = 0
while i < 6:
    plant1.grow()
    i += 1
print("=== Day 7 ===")
plant1.get_info()
print(f"Growth this week: +{i}cm")

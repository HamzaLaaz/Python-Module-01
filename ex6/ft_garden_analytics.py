"""
Exercise 6: Garden Analytics Platform
A comprehensive garden data analytics platform with nested components,
inheritance chains, and different method types.
"""


class GardenManager:
    """
    Main garden management system that handles multiple gardens.
    Includes nested statistics helper and class-level methods.
    """

    # Class variable to track total gardens
    total_gardens = 0
    gardens_registry = {}

    class GardenStats:
        """
        Nested helper class for calculating garden statistics.
        Performs analytics on plant collections.
        """

        def __init__(self):
            """Initialize statistics tracker."""
            self.plants_added = 0
            self.total_growth = 0

        def record_plant_addition(self):
            """Record a new plant being added."""
            self.plants_added += 1

        def record_growth(self, growth_amount):
            """Record plant growth."""
            self.total_growth += growth_amount

        def get_summary(self):
            """Get statistics summary."""
            return (
                f"Plants added: {self.plants_added}, "
                f"Total growth: {self.total_growth}cm"
                )

    def __init__(self, garden_name):
        """
        Initialize a garden manager.

        Args:
            garden_name: Name of the garden
        """
        self.garden_name = garden_name
        self.plants = []
        self.stats = GardenManager.GardenStats()

        # Update class-level tracking
        GardenManager.total_gardens += 1
        GardenManager.gardens_registry[garden_name] = self

    def add_plant(self, plant):
        """
        Add a plant to the garden.

        Args:
            plant: Plant instance to add
        """
        self.plants.append(plant)
        self.stats.record_plant_addition()
        print(f"Added {plant.name} to {self.garden_name}'s garden")

    def grow_all_plants(self):
        """Make all plants in the garden grow."""
        print(f"{self.garden_name} is helping all plants grow...")
        for plant in self.plants:
            old_height = plant.height
            plant.grow()
            growth = plant.height - old_height
            self.stats.record_growth(growth)
            print(f"{plant.name} grew {growth}cm")

    def generate_report(self):
        """Generate a detailed garden report."""
        print(f"\n=== {self.garden_name}'s Garden Report ===")
        print("Plants in garden:")

        regular_count = 0
        flowering_count = 0
        prize_count = 0

        for plant in self.plants:
            if isinstance(plant, PrizeFlower):
                prize_count += 1
                info = f"- {plant.name}: {plant.height}cm, {plant.color} flowers"
                if plant.is_blooming:
                    info += " (blooming)"
                info += f", Prize points: {plant.prize_points}"
                print(info)
            elif isinstance(plant, FloweringPlant):
                flowering_count += 1
                info = f"- {plant.name}: {plant.height}cm, {plant.color} flowers"
                if plant.is_blooming:
                    info += " (blooming)"
                print(info)
            else:
                regular_count += 1
                print(f"- {plant.name}: {plant.height}cm")

        print(self.stats.get_summary())
        print(f"Plant types: {regular_count} regular, {flowering_count} flowering, {prize_count} prize flowers")

    def calculate_garden_score(self):
        """
        Calculate total score for the garden based on all plants.

        Returns:
            Total garden score
        """
        total_score = 0
        for plant in self.plants:
            total_score += plant.height
            if isinstance(plant, PrizeFlower):
                total_score += plant.prize_points
        return total_score

    @classmethod
    def create_garden_network(cls, garden_names):
        """
        Class method to create multiple gardens at once.
        Works on the manager type itself.

        Args:
            garden_names: List of garden names to create

        Returns:
            List of GardenManager instances
        """
        gardens = []
        for name in garden_names:
            gardens.append(cls(name))
        return gardens

    @classmethod
    def get_total_gardens(cls):
        """
        Get the total number of gardens managed.

        Returns:
            Total number of gardens
        """
        return cls.total_gardens

    @classmethod
    def get_garden_by_name(cls, name):
        """
        Retrieve a garden by name from the registry.

        Args:
            name: Garden name to lookup

        Returns:
            GardenManager instance or None
        """
        return cls.gardens_registry.get(name)

    @staticmethod
    def validate_height(height):
        """
        Static utility method to validate plant height.
        Doesn't need specific garden or instance data.

        Args:
            height: Height value to validate

        Returns:
            True if valid, False otherwise
        """
        return height >= 0


class Plant:
    """
    Base plant class with common features.
    Foundation of the plant family tree.
    """

    def __init__(self, name, height):
        """
        Initialize a basic plant.

        Args:
            name: Plant name
            height: Initial height in cm
        """
        self.name = name
        self.height = height

    def grow(self):
        """Make the plant grow."""
        self.height += 1

    def get_info(self):
        """Get plant information."""
        return f"{self.name}: {self.height}cm"


class FloweringPlant(Plant):
    """
    Flowering plant that extends base Plant.
    Middle level of inheritance chain: Plant → FloweringPlant → PrizeFlower
    """

    def __init__(self, name, height, color):
        """
        Initialize a flowering plant.

        Args:
            name: Plant name
            height: Initial height in cm
            color: Flower color
        """
        super().__init__(name, height)
        self.color = color
        self.is_blooming = False

    def bloom(self):
        """Make the plant bloom."""
        self.is_blooming = True

    def get_info(self):
        """Get flowering plant information."""
        info = f"{self.name}: {self.height}cm, {self.color} flowers"
        if self.is_blooming:
            info += " (blooming)"
        return info


class PrizeFlower(FloweringPlant):
    """
    Prize-winning flower that extends FloweringPlant.
    Top level of inheritance chain: Plant → FloweringPlant → PrizeFlower
    """

    def __init__(self, name, height, color, prize_points):
        """
        Initialize a prize flower.

        Args:
            name: Plant name
            height: Initial height in cm
            color: Flower color
            prize_points: Points awarded for prizes
        """
        super().__init__(name, height, color)
        self.prize_points = prize_points

    def get_info(self):
        """Get prize flower information."""
        info = super().get_info()
        info += f", Prize points: {self.prize_points}"
        return info


if __name__ == "__main__":
    print("=== Garden Management System Demo ===\n")

    # Create gardens using class method
    gardens = GardenManager.create_garden_network(["Alice", "Bob"])
    alice_garden = gardens[0]
    bob_garden = gardens[1]

    # Create different types of plants showing inheritance chain
    oak = Plant("Oak Tree", 100)
    rose = FloweringPlant("Rose", 25, "red")
    sunflower = PrizeFlower("Sunflower", 50, "yellow", 10)

    # Add plants to Alice's garden
    alice_garden.add_plant(oak)
    alice_garden.add_plant(rose)
    alice_garden.add_plant(sunflower)

    # Make flowers bloom
    rose.bloom()
    sunflower.bloom()

    # Grow all plants
    print()
    alice_garden.grow_all_plants()

    # Generate report
    alice_garden.generate_report()

    # Add some plants to Bob's garden
    print()
    tulip = FloweringPlant("Tulip", 30, "pink")
    maple = Plant("Maple Tree", 60)
    bob_garden.add_plant(tulip)
    bob_garden.add_plant(maple)

    # Calculate and display garden scores
    print(f"\nGarden scores - Alice: {alice_garden.calculate_garden_score()}, Bob: {bob_garden.calculate_garden_score()}")

    # Demonstrate static method
    print(f"\nHeight validation test: {GardenManager.validate_height(100)}")

    # Show total gardens managed (class method)
    print(f"Total gardens managed: {GardenManager.get_total_gardens()}")

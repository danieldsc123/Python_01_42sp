class Plant:

    class Stats:

        def __init__(self) -> None:
            self._grow_calls = 0
            self._age_calls = 0
            self._show_calls = 0

        def record_grow(self) -> None:
            self._grow_calls += 1

        def record_age(self) -> None:
            self._age_calls += 1

        def record_show(self) -> None:
            self._show_calls += 1

        def show(self) -> None:
            print(f"Stats: {self._grow_calls} grow, "
                  f"{self._age_calls} age, {self._show_calls} show")

    def __init__(
        self, name: str, height: float, age: int, growth_rate: float
    ) -> None:
        self.name = name
        self._height = height
        self._age = age
        self.growth_rate = growth_rate
        self._stats = self.Stats()

    @staticmethod
    def is_older_than_year(age: int) -> bool:
        return age > 365

    @classmethod
    def create_anonymous(cls) -> "Plant":
        return cls("Unknown plant", 0.0, 0, 0.0)

    def grow(self) -> None:
        self._height += self.growth_rate
        self._stats.record_grow()

    def age(self) -> None:
        self._age += 1
        self._stats.record_age()

    def show(self) -> None:
        print(f"{self.name}: {round(self._height, 1)}cm, "
              f"{self._age} days old")
        self._stats.record_show()

    def show_stats(self) -> None:
        self._stats.show()


class Flower(Plant):

    def __init__(
        self, name: str, height: float, age: int,
        growth_rate: float, color: str
    ) -> None:
        super().__init__(name, height, age, growth_rate)
        self.color = color
        self._is_blooming = False

    def bloom(self) -> None:
        self._is_blooming = True

    def show(self) -> None:
        super().show()
        print(f"Color: {self.color}")
        if self._is_blooming:
            print(f"{self.name} is blooming beautifully!")
        else:
            print(f"{self.name} has not bloomed yet")


class Tree(Plant):

    def __init__(
        self, name: str, height: float, age: int,
        growth_rate: float, trunk_diameter: float
    ) -> None:
        super().__init__(name, height, age, growth_rate)
        self.trunk_diameter = trunk_diameter
        self._shade_calls = 0

    def produce_shade(self) -> None:
        self._shade_calls += 1
        print(f"Tree {self.name} now produces a shade of "
              f"{round(self._height, 1)}cm long and "
              f"{round(self.trunk_diameter, 1)}cm wide.")

    def show(self) -> None:
        super().show()
        print(f"Trunk diameter: {round(self.trunk_diameter, 1)}cm")

    def show_stats(self) -> None:
        super().show_stats()
        print(f"{self._shade_calls} shade")


class Vegetable(Plant):

    def __init__(
        self, name: str, height: float, age: int,
        growth_rate: float, harvest_season: str
    ) -> None:
        super().__init__(name, height, age, growth_rate)
        self.harvest_season = harvest_season
        self.nutritional_value = 0

    def age(self) -> None:
        super().age()
        self.nutritional_value += 1

    def show(self) -> None:
        super().show()
        print(f"Harvest season: {self.harvest_season}")
        print(f"Nutritional value: {self.nutritional_value}")


class Seed(Flower):

    def __init__(
        self, name: str, height: float, age: int,
        growth_rate: float, color: str, seeds: int
    ) -> None:
        super().__init__(name, height, age, growth_rate, color)
        self._seeds_after_bloom = seeds

    def show(self) -> None:
        super().show()
        if self._is_blooming:
            print(f"Seeds: {self._seeds_after_bloom}")
        else:
            print("Seeds: 0")

    def age(self) -> None:
        self._age += 20
        self._stats.record_age()


def display_statistics(plant: Plant) -> None:
    print(f"[statistics for {plant.name}]")
    plant.show_stats()


if __name__ == "__main__":
    print("=== Garden statistics ===")
    print("=== Check year-old")
    print("Is 30 days more than a year? ->",
          Plant.is_older_than_year(30))
    print("Is 400 days more than a year? ->",
          Plant.is_older_than_year(400))

    print("=== Flower")
    flower = Flower("Rose", 15.0, 10, 8.0, "red")
    flower.show()
    display_statistics(flower)
    print("[asking the rose to grow and bloom]")
    flower.grow()
    flower.bloom()
    flower.show()
    display_statistics(flower)

    print("=== Tree")
    tree = Tree("Oak", 200.0, 365, 0.5, 5.0)
    tree.show()
    display_statistics(tree)
    print("[asking the oak to produce shade]")
    tree.produce_shade()
    display_statistics(tree)

    print("=== Seed")
    seed = Seed("Sunflower", 80.0, 45, 30.0, "yellow", 42)
    seed.show()
    print("[make sunflower grow, age and bloom]")
    seed.grow()
    seed.age()
    seed.bloom()
    seed.show()
    display_statistics(seed)

    print("=== Anonymous")
    anonymous = Plant.create_anonymous()
    anonymous.show()
    display_statistics(anonymous)

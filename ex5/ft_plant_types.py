class Plant:

    def __init__(
        self,
        name: str,
        height: float,
        age: int,
        growth_rate: float
    ) -> None:
        self.name = name
        self._height = height
        self._age = age
        self.growth_rate = growth_rate

    def get_height(self) -> float:
        return self._height

    def get_age(self) -> int:
        return self._age

    def grow(self) -> None:
        self._height += self.growth_rate

    def age(self) -> None:
        self._age += 1

    def show(self) -> None:
        print(
            f"{self.name}: "
            f"{round(self._height, 1)}cm, "
            f"{self._age} days old"
        )


class Flower(Plant):

    def __init__(
        self,
        name: str,
        height: float,
        age: int,
        growth_rate: float,
        color: str
    ) -> None:
        super().__init__(name, height, age, growth_rate)
        self.color = color

    def bloom(self) -> None:
        print(f"{self.name} is blooming beautifully!")

    def show(self) -> None:
        super().show()
        print(f"Color: {self.color}")


class Tree(Plant):

    def __init__(
        self,
        name: str,
        height: float,
        age: int,
        growth_rate: float,
        trunk_diameter: float
    ) -> None:
        super().__init__(name, height, age, growth_rate)
        self.trunk_diameter = trunk_diameter

    def produce_shade(self) -> None:
        print(f"{self.name} provides refreshing shade!")

    def show(self) -> None:
        super().show()
        print(f"Trunk diameter: {self.trunk_diameter}cm")


class Vegetable(Plant):

    def __init__(
        self,
        name: str,
        height: float,
        age: int,
        growth_rate: float,
        nutritional_value: int
    ) -> None:
        super().__init__(name, height, age, growth_rate)
        self.nutritional_value = nutritional_value

    def improve_nutrition(self) -> None:
        self.nutritional_value += 1

    def show(self) -> None:
        super().show()
        print(
            f"Nutritional value: "
            f"{self.nutritional_value}"
        )


if __name__ == "__main__":

    flower = Flower(
        "Rose",
        25.0,
        30,
        0.8,
        "Red"
    )

    tree = Tree(
        "Oak",
        150.0,
        365,
        0.5,
        45.0
    )

    vegetable = Vegetable(
        "Carrot",
        15.0,
        20,
        0.4,
        10
    )

    print("=== FLOWER ===")
    flower.show()
    flower.bloom()

    print()

    print("=== TREE ===")
    tree.show()
    tree.produce_shade()

    print()

    print("=== VEGETABLE ===")
    vegetable.show()

    for _ in range(20):
        vegetable.grow()
        vegetable.age()
        vegetable.improve_nutrition()

    print()
    print("=== AFTER 20 DAYS ===")
    vegetable.show()

class Plant:

    def __init__(
        self, name: str, height: float, age: int, growth_rate: float
    ) -> None:
        self.name = name
        self._height = height
        self._age = age
        self.growth_rate = growth_rate

    def get_height(self) -> float:
        return self._height

    def get_age(self) -> int:
        return self._age

    def set_height(self, height: float) -> None:
        if height < 0:
            print(f"{self.name}: Error, height can't be negative")
            print("Height update rejected")
            return
        self._height = height

    def set_age(self, age: int) -> None:
        if age < 0:
            print(f"{self.name}: Error, age can't be negative")
            print("Age update rejected")
            return
        self._age = age

    def show(self) -> None:
        print(
            f"{self.name}: {round(self.get_height(), 1)}cm, "
            f"{self.get_age()} days old"
        )


if __name__ == "__main__":
    print("=== Garden Security System ===")
    plant = Plant("Rose", 15.0, 10, 0.8)

    print("Plant created:", end=" ")
    plant.show()

    plant.set_height(25.0)
    print(f"Height updated: {plant.get_height():g}cm")

    plant.set_age(30)
    print(f"Age updated: {plant.get_age()} days")

    plant.set_height(-10)
    plant.set_age(-5)

    print("Current state:", end=" ")
    plant.show()

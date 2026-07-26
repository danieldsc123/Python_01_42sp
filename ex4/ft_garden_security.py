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
            return
        self._height = height

    def set_age(self, age: int) -> None:
        if age < 0:
            return
        self._age = age

    def show(self) -> None:
        print(
            f"{self.name}: {round(self.get_height(), 1)}cm, "
            f"{self.get_age()} days old"
        )


if __name__ == "__main__":
    plant = Plant("Rose", 25.0, 30, 0.8)

    print("Plant created:", end=" ")
    plant.show()

    plant.set_height(35.5)
    print("Height updated:", end=" ")
    print(f"{plant.get_height()}cm")

    plant.set_age(45)
    print("Age updated:", end=" ")
    print(f"{plant.get_age()} days")

    plant.set_height(-10)
    plant.set_age(-5)

    print("After invalid updates:", end=" ")
    plant.show()

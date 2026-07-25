class Plant():
    def show(self) -> None:
        print(
            f"{self.name}: {round(self.height, 1)}cm, "
            f"{self.age_days} days old"
        )

    def __init__(
        self, name: str, height: float, age: int, growth_rate: float
    ) -> None:
        self.name = name
        self.height = height
        self.age_days = age
        self.growth_rate = growth_rate

    def grow(self) -> None:
        self.height += self.growth_rate

    def age(self) -> None:
        self.age_days += 1


if __name__ == "__main__":
    rose = Plant("Rose", 25.0, 30, 0.8)
    tulip = Plant("Tulip", 18.5, 12, 0.5)
    oak = Plant("Oak", 150.0, 365, 0.2)
    sunflower = Plant("Sunflower", 45.0, 20, 1.1)
    cactus = Plant("Cactus", 12.0, 180, 0.1)

    rose.show()
    tulip.show()
    oak.show()
    sunflower.show()
    cactus.show()

    plants = [rose, tulip, oak, sunflower, cactus]

    for plant in plants:
        plant.show()

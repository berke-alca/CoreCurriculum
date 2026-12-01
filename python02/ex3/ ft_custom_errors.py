class GardenError(Exception):
    print("Testing catching all garden errors...")


class PlantError(GardenError):
    print("The tomato plant is wilting!")


class WaterError(GardenError):
    print("Not enough water in the tank")

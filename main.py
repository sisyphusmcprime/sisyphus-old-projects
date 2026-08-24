from calcVolOfshape import ifWater

# Calculates the size of a complex 3 dimensional object made of 3 rectangular prisms measured in decimetres and sees if
# x amount of liters of water will fill it.

def main():
    firstPrism = [int(dim) for dim in input("Provide the dimensions for the first prism in the form X, Y, Z: ").split(",")]
    secondPrism = [int(dim) for dim in input("Provide the dimensions for the second prism in the form X, Y, Z: ").split(",")]
    thirdPrism = [int(dim) for dim in input("Provide the dimensions for the third prism in the form X, Y, Z: ").split(",")]

    liters = int(input("Provide the amount of liters you want to check for: "))

    ifWater(firstPrism[0], firstPrism[1], firstPrism[2], secondPrism[0], secondPrism[1], secondPrism[2], thirdPrism[0], [1], thirdPrism[2], liters)

if __name__ == "__main__":
    main()

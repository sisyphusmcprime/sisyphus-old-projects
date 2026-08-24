import sys

###
PIN = input(
        "Provide a 4 digit pin: \n"
)
pinLength = len(PIN)
for i in range(10**pinLength):
    strI = str(i)
    lengthOfI = len(strI)
    numOfZero = pinLength - lengthOfI
    prefixZero = ""
    for j in range(numOfZero):
        prefixZero += "0"
    possiblePIN = prefixZero + str(i)
    # 	sys.stdout.write(".")
    print("-", end="")
    if possiblePIN == str(PIN):
        breakUp = i // 3
        print(" ")
        print(" ")
        print(
            "The PIN is broken! It was",
            possiblePIN,
            ". The cycles taken to find it were",
            i,
            ". The number of locks on an iPad that would happen would be",
            i // 3,
            ". The minutes that it would take would be",
            breakUp * 15,
        )
        break

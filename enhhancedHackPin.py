#####-----------------------------#####
def addZeroAndCheck(posPin):
    digLen = len(PIN)
    prefixZero = ""
    numOfZero = digLen - len(str(posPin))
    for i in range(numOfZero):
        prefixZero = prefixZero + "0"
    compDig = prefixZero + str(posPin)
    if compDig == PIN:
        return True
    else:
        return False


#####-----------------------------#####
#####-----------------------------#####
def binarySearchofPIN(minR, maxR):
    count = 0
    length = maxR - minR
    mid = length // 2
    TORF = addZeroAndCheck(mid)
    count += 1
    if TORF == True:
        print(
            "The integer code you inserted was determined! The cycles it foregone was",
            count,
        )
    else:
        binarySearchofPIN(minR, mid)
        binarySearchofPIN(mid, maxR)


#####-----------------------------#####
#####-----------------------------#####
def main():
    global PIN
    PIN = input(
            "Provide a 4 digit pin: \n"
    )
    maxG = (10 ** len(PIN)) - 1
    minG = 0
    booleanSearch = binarySearchofPIN(minG, maxG)


main()

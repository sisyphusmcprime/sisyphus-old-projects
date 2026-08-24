import time
#---#
def displayMenu():
	playBool = False
	print("Welcome (back) to the Running Game!")
	print("--")
	play = input("Do you want to play? (y/n)")
	if play == "y":
		playBool = True

    #if playBool == True:
	#	return 0
	#else:
	#	quit()

def manDisplayMenu(currentInput):
	menBool = False
	if currentInput == "m":
		menBool = True
	if menBool == True:
		displayMenu()

#-HEALTH---------------------------#
def displayLives(noOfLives):
	print(" _______ ")
	print("|LIVES:", noOfLives, "|")
	print(" ------- ")

def gameOver(frameHt, frameW):
	posX = ""
	posY = 0 # inc for \n command
	for x in range(len((frameW / 2) - 5):
		posX += " "
	for y in range(len(frameHt / 2):
		posY += 1
	#---------------------#
	for py in range(posY):
		print("\n")
	print("GAME  OVER")
	time.sleep(10)
	displayMenu()

def lives(noOfLives, numberOfDeaths, frameHt, frameW):
	noOfDisplayLives = noOfLives - noOfDeaths
	if noOfDisplayLives == 0:
		time.sleep(2)
		gameOver(frameHt, frameW)
	else:
		displayLives(noOfDisplayLives)
#-COINS----------------------------#
def displayCoins(coinsInc):
	posX = "         "
	print(posX, " _______ ")
	print(posX, "|COINS:", coinsInc,"|")
	print(posX, " ------- ")
	
def coins(noOfCoins, health):
	if noOfCoins > 99:
		health += 1
		noOfCoins - 100
		displayCoins(noOfCoins)
#----------------------------------#
def displayEdgeOfScreen(frameW, frameHt):
	for i in range(frameW):
		print("-")
	for j in range(frameHt):
		print("\n")
	for k in range(frameW):
		print("-")

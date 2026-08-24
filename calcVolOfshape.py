def findClassicVol(l, w, h):
	V = l * w * h
	return V

def findVolOfShape(l1, w1, h1, l2, w2, h2, l3, w3, h3 ):
	TV = findClassicVol(l1, w1, h1) + findClassicVol(l2, w2, h2) + findClassicVol(l3, w3, h3)
	return TV

def ifWater(l1, w1, h1, l2, w2, h2, l3, w3, h3, liter ):
	VOL = findVolOfShape(l1, w1, h1, l2, w2, h2, l3, w3, h3)
	if liter > VOL:
		excess = liter - VOL
		print("It overflowed! The excess water is: ",  excess, ". The volume of the shape is: ", VOL)
	elif liter < VOL:
		air = VOL - liter
		print("Aww. It didn't overflow. The space not filled is", air, ". The volume of the shape is: ", VOL)
	else:
		print("The liters perfectly fit the volume. The volume is:", VOL)


ifWater(3, 8, 2, 3, 6, 2, 4, 2, 2, 50)	

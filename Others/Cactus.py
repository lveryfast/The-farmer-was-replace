R = 22
#rows
C = 22
#cols
def PC():
	#Plant cactus
	clear()
	for i in range(get_world_size()):
		for j in range(get_world_size()):
			till()
			plant(Entities.Cactus)
			move(East)
		move(North)
		
def MX(XT):
	#Move to X pos
	#XT = X Target
	XC = get_pos_x()
	#XC = X current
	MN = XT - XC
	#MN = Moves Needed
	if MN > 0:
		D = East
		#D = direction
	else:
		D = West
	for i in range(abs(MN)):
		move(D)

def MY(YT):
	#Move to Y pos
	#YT = Y Target
	YC = get_pos_y()
	#YC = Y Current
	MN = YT - YC
	if MN > 0:
		D = North
		#D = direction
	else:
		D = South
	for i in range(abs(MN)):
		move(D)

def GO():
	#Go to Origin
	MX(0)
	MY(0)

def SR():
	#sort row
	# Assume drone is at the first column
	for i in range(R):
		swapped = False
		for j in range(0, C - i - 1):
			MX(j)
			if measure() > measure(East):
				swap(East)
				swapped = True
		if not swapped:
			break

def SAR():
	#Sort All Rows
	MX(0)
	for i in range(R):
		MX(i)
		SR()
		
def SC():
	#Sort Columns
	# Assume drone is at the first row
	for i in range(C):
		swapped = False
		for j in range(0, R - i - 1):
			move_to_y_pos(j)
			if measure() > measure(North):
				swap(North)
				swapped = True
		if not swapped:
			break
			
def SAC():
	#Sort All Columns
	MY(0)
	for i in range(C):
		MX(i)
		SC()
		
def SACa():
	#Sort All Cactus
	SAR()
	SAC()

while True:
	PC()		
	GO()
	SACa()
	harvest()
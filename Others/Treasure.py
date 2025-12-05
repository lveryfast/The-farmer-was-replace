AD = [North, South, East, West]
#AD = all directions
def OD(D):
	#Opposite direction
	#D = direction
	if D == North:
		return South
	elif D == East:
		return West
	elif D == South:
		return North
	elif D == West:
		return East

def EO(D):
	#Explore option
	if get_entity_type() == Entities.Treasure:
		harvest()
		return True

	if not move(D):
		return False
	
	for ED in AD:
		#ED = Explore direction
		if OD(ED) != D:
			if EO(ED):
				return True
	
	move(OD(D))

while True:
	clear()
	change_hat(Hats.Gold_Hat)
	plant(Entities.Bush)
	n_substance = get_world_size() * 2 * num_unlocked(Unlocks.Mazes)
	use_item(Items.Weird_Substance, n_substance)


	for D in AD:
		if EO(D):
			break
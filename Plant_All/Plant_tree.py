def PT():
	#This function is used to plant trees in a specific pattern
	if get_entity_type() == Entities.Tree:
		move(East)
		move(East)
	else:
		for i in range(32):
			if get_pos_x() == 1:
				plant(Entities.Tree)
				move(North)
			elif get_pos_x() == 4:
				plant(Entities.Tree)
				move(North)
			elif get_pos_x() == 7:
				plant(Entities.Tree)
				move(North)
			elif get_pos_x() == 10:
				plant(Entities.Tree)
				move(North)
			elif get_pos_x() == 13:
				plant(Entities.Tree)
				move(North)
			elif get_pos_x() == 16:
				plant(Entities.Tree)
				move(North)
			elif get_pos_x() == 19:
				plant(Entities.Tree)
				move(North)
			elif get_pos_x() == 22:
				plant(Entities.Tree)
				move(North)
			elif get_pos_x() == 25:
				plant(Entities.Tree)
				move(North)
			elif get_pos_x() == 28:
				plant(Entities.Tree)
				move(North)
			elif get_pos_x() == 31:
				plant(Entities.Tree)
				move(North)
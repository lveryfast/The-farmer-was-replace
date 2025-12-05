def PC():
	#This function plants carrots in a specific pattern
	if get_entity_type() == Entities.Carrot:
		move(East)
	else:
		for i in range(32):
			if get_pos_x() == 0:
				till()
				plant(Entities.Carrot)
				move(North)
			elif get_pos_x() == 3:
				till()
				plant(Entities.Carrot)
				move(North)
			elif get_pos_x() == 6:
				till()
				plant(Entities.Carrot)
				move(North)
			elif get_pos_x() == 9:
				till()
				plant(Entities.Carrot)
				move(North)
			elif get_pos_x() == 12:
				till()
				plant(Entities.Carrot)
				move(North)
			elif get_pos_x() == 15:
				till()
				plant(Entities.Carrot)
				move(North)
			elif get_pos_x() == 18:
				till()
				plant(Entities.Carrot)
				move(North)
			elif get_pos_x() == 21:
				till()
				plant(Entities.Carrot)
				move(North)
			elif get_pos_x() == 24:
				till()
				plant(Entities.Carrot)
				move(North)
			elif get_pos_x() == 27:
				till()
				plant(Entities.Carrot)
				move(North)
			elif get_pos_x() == 30:
				till()
				plant(Entities.Carrot)
				move(North)
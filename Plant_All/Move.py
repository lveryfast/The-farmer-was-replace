def M():
	#This function moves the entity
	move(North)
	if get_pos_y() == 0 and get_entity_type() == Entities.Grass:
		move(East)
	
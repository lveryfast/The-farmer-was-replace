def HH():
	#This function harvests hay from grass entities
	if get_entity_type()==Entities.Grass and can_harvest():
			harvest()
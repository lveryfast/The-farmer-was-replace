def HC():
		#This function harvests and replants carrots
		if get_entity_type()==Entities.Carrot and can_harvest():
				harvest()
				plant(Entities.Carrot)
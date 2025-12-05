def HT():
		#This function harvests and replants trees
		if get_entity_type()==Entities.Tree and can_harvest():
			harvest()
			plant(Entities.Tree)
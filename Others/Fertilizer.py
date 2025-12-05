def F():
	#This function uses fertilizer on a tree if the player is near one
	if get_entity_type() == Entities.Tree:
		use_item(Items.Fertilizer)
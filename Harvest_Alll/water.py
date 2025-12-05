def W():
	#This function will check if water is below 75% and use a water item if needed
	if get_water()<=0.75:
			use_item(Items.Water)
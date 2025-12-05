import water
def P():
	#Plant
	clear()
	set_world_size(10)
	change_hat(Hats.Sunflower_Hat)
	for i in range(get_world_size()):
		for j in range(get_world_size()):
			till()
			plant(Entities.Sunflower)
			move(North)
		move(East)
def HS():
	#Harvest sunflower
	for i in range(get_world_size()):
		for j in range(get_world_size()):
			water.W()
			if get_entity_type() == Entities.Sunflower:
				harvest()
				plant(Entities.Sunflower)
				move(North)
		move(East)
def AS():
	#All sunflower
	MaxP = 10000
	#Max power
	P()
	while True:
		HS()
		if num_items(Items.Power) > MaxP:
			break
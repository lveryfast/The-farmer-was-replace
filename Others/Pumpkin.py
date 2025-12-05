import water
import sunflower
def P():
	#Plant
	clear()
	change_hat(Hats.Pumpkin_Hat)
	for i in range(get_world_size()):
		for j in range(get_world_size()):
			till()
			plant(Entities.Pumpkin)
			move(North)
			water.W()
		move(East)
def P2():
	#Plant 2
	for i in range(get_world_size()):
		for j in range(get_world_size()):
			plant(Entities.Pumpkin)
			move(North)
			water.W()
		move(East)
def HP():
	#Harvest pumkin
	pumpkin = 0
	for i in range(get_world_size()):
		for j in range(get_world_size()):
			if get_entity_type() == Entities.Dead_Pumpkin:
				plant(Entities.Pumpkin)
			if get_entity_type() == Entities.Pumpkin and can_harvest():
				pumpkin = pumpkin + 1
			if pumpkin == get_world_size() * get_world_size():
				harvest()
		move(North)
	move(East)
P()
while True:
	MP = 1000
	if num_items(Items.Power) < MP:
		sunflower.AS()
	HP()
	P2()
		
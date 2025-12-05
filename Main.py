import sunflower
import Plant_all
import all
#Importing necessary modules for automation
#This script is the main script to run the all harvest and all plant automation
clear()
change_hat(Hats.Tree_Hat)
while True:
	Plant_all.PA()
	if get_pos_x() == 31 and get_pos_y() == 0:
		move(East)
		break
if get_pos_x() == 0 and get_pos_y() == 0:
	while True:
		MP = 1000
		#min power
		if num_items(Items.Power) < MP:
			sunflower.AS()
			while True:
				Plant_all.PA()
				if get_pos_x() == 31 and get_pos_y() == 0:
					move(East)
					break
		for i in range(get_world_size()):
			move(North)
			all.HA()
		move(East)
import time

modes = {"0", "1", "2", "3", "4", "5", "6"}

print("""====================
Mudkip's Simple
Sonic Robo Blast 2
Mod Profile Manager!
====================""")
print("--------------------")
print("Modes:")
print("0 - Help")
print("1 - Input SRB2 directory")
print("2 - View addons")
print("3 - Make a profile")
print("4 - Manage a profile")
print("5 - Make a shortcut from profile")
print("6 - Exit")
print("--------------------")

while True:
    mode = input("Select a mode (0-6): ").strip()
    
    if mode not in modes:
        print("Invalid mode.")
        continue
 
 
    if mode == "0":
								print("--------------------")
								print("0 - You're here")
								print("1 - Input directory of the SRB2 game folder with data")
								print("2 - View addons from your addons folder")
								print("3 - Make a mod profile with a name")
								print("5 - Outputs the needed stuff to make a shortcut")
								print("4 - Delete a mod profile")
								print("6 - Exits the tool")
								print("--------------------")
			 
    if mode == "6":
								print("Exiting...")
								time.sleep(2)
								break
				
    if mode == "1":
								print("not yet")
				
    if mode == "2":
								print("not y2et")
				
    if mode == "3":
								print("not ye3t")
				
    if mode == "4":
								print("not ye4t")
				
    if mode == "5":
								print("not ye5t")
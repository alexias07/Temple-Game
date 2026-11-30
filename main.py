import random #for random number

#lists and returns all of the classes
def getClasses():
    classes = {
    "Warrior" : lambda: {"HP": 100, "Attack": 10, "Stealth": 5},
    "Mage" : lambda: {"HP": 70, "Attack": 15, "Stealth": 10},
    "Rogue" : lambda: {"HP": 85, "Attack": 12, "Stealth": 15}    
    }
    return classes

#-------------------select classes-------------------------
#player selects a class and sees their starting statistics
def selectClass(classes):
    wStats = classes["Warrior"]()
    mStats = classes["Mage"]()
    rStats = classes["Rogue"]()
    print(f"Warrior: {wStats}\nMage: {mStats}\nRogue: {rStats}")
    while True:
        playerClass = input("Select your class! ")

#failsafe/easier way to assign class
    #letters in all of them: a, r, e, o, g
        warriorLetters = "wiWI"
        mageLetters = "mM"
        rogueLetters = "ruRU"

        if any(x in warriorLetters for x in playerClass):
            playerClass = "Warrior"
            maxHP = 100

        elif any(x in mageLetters for x in playerClass):
            playerClass = "Mage"
            maxHP = 70

        elif any(x in rogueLetters for x in playerClass):    
            playerClass = "Rogue"
            maxHP = 85
       
        if playerClass in classes:
            playerStats = classes[playerClass]()
            playerStats["Gold"] = 0
            print("\nYou have chosen the ", playerClass.strip().lower(), "!", sep = "")

            name = input(f"\nEnter a name for your {playerClass}: ")
            playerStats["Name"] = name.title()

            print("\nYour stats: " + " | ".join("{}: {}".format(stat, value) for stat, value in playerStats.items()), "\n", sep = "")

            possibleItems = {"Small Health Potion" : 10,
                             "Medium Health Potion" : 20,
                             "Large Health Potion" : 30}

            playerItems = []
            return playerClass, playerStats, playerItems, possibleItems, maxHP

        else:
            print("Invalid class. Please select again.\n")

#------------------------random num lambdas-----------------------
luckNum = lambda: random.randint(1, 20) #random number lambda

stepNum = lambda: random.randint(4, 6) #random step lambda

goldNum = lambda: random.randint(1, 4) #random number of gold

#------------------------treasure---------------------------
#random treasures for the treasure discovery encounter
def treasureDiscovery(playerStats, playerItems, possibleItems):
    fate = luckNum() #random number for luck

    if fate >= 11: #gold
        print("You found a vase with some gold inside!")
        choice = input("Would you like to take it? (Y/N) ").strip().lower()

        #check choice
        while choice != "y" and choice != "n":
            choice = input("Please enter Y or N for your choice. ").strip().lower()

        if choice == "y":
            outcome = luckNum() #new random number for luck

            if outcome > 10:
                print("\nCongratulations! You've found 7 gold.")
                playerStats["Gold"] += 7
                print("\nYour stats: " + " | ".join("{}: {}".format(stat, value) for stat, value in playerStats.items()), "\n", sep = "")

            else:
                print("\nCongratulations! You've found 5 gold.")
                playerStats["Gold"] += 5
                print("\nYour stats: " + " | ".join("{}: {}".format(stat, value) for stat, value in playerStats.items()), "\n", sep = "")

        else:
            print("\nYou continue on your adventure.")
            print("\nYour stats: " + " | ".join("{}: {}".format(stat, value) for stat, value in playerStats.items()), "\n", sep = "")

    elif fate >= 3: #potion
        print("You found a treasure chest! There might be something inside...")

        #checks if inventory is less than 4
        if len(playerItems) < 4:
            
            choice = input("Would you like to open the treasure chest? If there is something inside, this will take up an inventory slot. (Y/N) ").strip().lower()

            #check choice
            while choice != "y" and choice != "n":
                choice = input("Please enter Y or N for your choice. ").strip().lower()

            if choice == "y":
                potion = random.choice(list(possibleItems))
                
                if potion == "Small Health Potion":
                    if "small potion" not in playerItems:
                        playerItems.append("small potion")
                        print(f"\nCongratulations! You've found a {[key for key in possibleItems.keys()][0].strip().lower()} worth {[value for value in possibleItems.values()][0]} HP.")
                        print(f"\nAdded {potion.strip().lower()} to inventory!")
                    else:
                        print("\nThere's nothing in the treasure chest.")

                if potion == "Medium Health Potion":
                    if "medium potion" not in playerItems:
                        playerItems.append("medium potion")
                        print(f"\nCongratulations! You've found a {[key for key in possibleItems.keys()][1].strip().lower()} worth {[value for value in possibleItems.values()][1]} HP.")
                        print(f"\nAdded {potion.strip().lower()} to inventory!")
                    else:
                        print("\nThere's nothing in the treasure chest.")

                if potion == "Large Health Potion":
                    if "large potion" not in playerItems:
                        playerItems.append("large potion")
                        print(f"\nCongratulations! You've found a {[key for key in possibleItems.keys()][2].strip().lower()} worth {[value for value in possibleItems.values()][2]} HP.")                        
                        print(f"\nAdded {potion.strip().lower()} to inventory!")
                    else:
                        print("\nThere's nothing in the treasure chest.")

                print("\nYou continue on your adventure.")
                print("\nYour stats: " + " | ".join("{}: {}".format(stat, value) for stat, value in playerStats.items()), "\n", sep = "")

        else:
            print("\nUnfortunately, your inventory is full so you can't take the potion.")
            print("\nYou continue on your adventure.")
            print("\nYour stats: " + " | ".join("{}: {}".format(stat, value) for stat, value in playerStats.items()), "\n", sep = "")

    else: #enchanted weapon
        #check if enchantment book has been taken already
        if "enchantment book" in playerItems:
            print("You look up and see an empty shelf where a book could have been.")
            print("\nYou continue on your adventure.")
            print("\nYour stats: " + " | ".join("{}: {}".format(stat, value) for stat, value in playerStats.items()), "\n", sep = "")

        else:
            print("You found an enchantment book!")

            #checks if inventory is less than 4
            if len(playerItems) < 4:

                choice = input("Would you like to take it? This will take up an inventory slot. (Y/N) ").strip().lower()

                #check choice
                while choice != "y" and choice != "n":
                    choice = input("Please enter Y or N for your choice. ").strip().lower()

                if choice == "y":
                    print("\nThe enchanted book is has made your weapon stronger! It increases your attack by 4.")
                    playerStats["Attack"] += 4
                    playerItems.append("enchantment book")
                    print("\nYour stats: " + " | ".join("{}: {}".format(stat, value) for stat, value in playerStats.items()), "\n", sep = "")

            else:
                print("\nUnfortunately, your inventory is full so you can't take the enchantment book.")
                print("\nYou continue on your adventure.")
                print("\nYour stats: " + " | ".join("{}: {}".format(stat, value) for stat, value in playerStats.items()), "\n", sep = "")

#---------------------------puzzle------------------------
#random puzzles for the puzzle encounter
def solvePuzzle(playerStats):
    fate = luckNum() #random number for luck
    
    if fate >= 15: #locked door
        print("You've found a locked door! Would you like to attempt to open it?")
        print("You have a 50% chance to unlock the door, and a 50% chance that something bad will be inside!")
        choice = input("Would you like to unlock the door? (Y/N) ").strip().lower()

        #check choice
        while choice != "y" and choice != "n":
            choice = input("Please enter Y or N for your choice. ").strip().lower()

        if choice == "y":
            outcome = luckNum()

            if outcome > 10:
                print("\nCongratulations! You've found 5 gold.")
                playerStats["Gold"] += 5
                print("\nYour stats: " + " | ".join("{}: {}".format(stat, value) for stat, value in playerStats.items()), "\n", sep = "")

            else:
                print("\nUnfortunately, the door is still closed. Better luck next time!")
                print("\nYour stats: " + " | ".join("{}: {}".format(stat, value) for stat, value in playerStats.items()), "\n", sep = "")

        else:
            print("\nYou walk away from the door, never knowing if it could unlock.")
            print("\nYou continue on your adventure.")
            print("\nYour stats: " + " | ".join("{}: {}".format(stat, value) for stat, value in playerStats.items()), "\n", sep = "")

    elif fate >= 5: #magical riddle
        print("You've found a piece of paper with a magical riddle! Would you like to try and solve it?")
        print("You have a 50% chance to be cursed.")
        choice = input("Would you like to read the riddle? (Y/N) ").strip().lower()

        #check choice
        while choice != "y" and choice != "n":
            choice = input("Please enter Y or N for your choice. ").strip().lower()

        if choice == "y":
            outcome = luckNum()

            if outcome > 10:
                print("\nCongratulations! Your attack has increased by 1.")
                playerStats["Attack"] += 1
                print("\nYour stats: " + " | ".join("{}: {}".format(stat, value) for stat, value in playerStats.items()), "\n", sep = "")

            else:
                print("\nUnfortunately, you have been cursed. Your attack has decreased by 1.")
                playerStats["Attack"] -= 1
                print("\nYour stats: " + " | ".join("{}: {}".format(stat, value) for stat, value in playerStats.items()), "\n", sep = "")

        else:
            print("\nYou put the paper down and will never know what it says.")
            print("\nYou continue on your adventure.")
            print("\nYour stats: " + " | ".join("{}: {}".format(stat, value) for stat, value in playerStats.items()), "\n", sep = "")

    else: #toll
        print("Your route has been blocked by a large monster. You can either give it 5 gold or try to run.")
        print("You have a 50% chance of running away successfully, but it will decrease your HP by 10.")
        choice = input("Would you like to try running away? (Y/N) ").strip().lower()

        #check choice
        while choice != "y" and choice != "n":
            choice = input("Please enter Y or N for your choice. ").strip().lower()

        if choice == "y":

            if playerStats["Gold"] <= 0:
                print("\nYou have no gold for the monster to collect. While you don't lose any HP, you are embarrassed.")
                print("\nYou continue with your adventure.")
                print("\nYour stats: " + " | ".join("{}: {}".format(stat, value) for stat, value in playerStats.items()), "\n", sep = "")

            else:

                outcome = luckNum()

                if playerStats["Stealth"] > 10:
                    outcome += 2 #higher stealth = higher chance of escaping

                if outcome > 10:
                    print("\nYou make a successful escape! Unfortunately, you lost 5 HP from a mini heart attack.")
                    playerStats["HP"] -= 5

                    #check hp
                    checkHP(playerStats)

                else: #check gold amount
                    if playerStats["Gold"] >= 5:
                        randomGold = goldNum()

                        if randomGold > playerStats["Gold"]:
                            randomGold = playerStats["Gold"]

                        playerStats["Gold"] -= randomGold
                        print(f"\nUnfortunately, you tripped and fell when you tried running away. You have lost {randomGold} gold and 10 HP.")
                        playerStats["HP"] -= 10

                        #check hp
                        checkHP(playerStats)

                    elif playerStats["Gold"] > 0 and playerStats["Gold"] < 5:
                        randomGold = goldNum()
                        playerStats["Gold"] -= randomGold
                        print(f"\nUnfortunately, you tripped and fell when you tried running away. You have lost {randomGold} gold and 10 HP.")
                        playerStats["HP"] -= 10

                        #check hp
                        checkHP(playerStats)

        else: #choice 'n'
            if playerStats["Gold"] <= 0:
                print("\nYou have no gold for the monster to collect. While you don't lose any HP, you are embarrassed.")
                print("\nYou continue with your adventure.")
                print("\nYour stats: " + " | ".join("{}: {}".format(stat, value) for stat, value in playerStats.items()), "\n", sep = "")

            elif playerStats["Gold"] >= 5:
                playerStats["Gold"] -= 5
                print("\nYou give the large monster 5 gold and they bow before disappearing.")
                print("\nYou continue on your adventure.")
                print("\nYour stats: " + " | ".join("{}: {}".format(stat, value) for stat, value in playerStats.items()), "\n", sep = "")

            else:
                print("\nYou don't have enough gold to pay the monster. You try to run!")
                outcome = luckNum()

                if playerStats["Stealth"] > 10:
                    outcome += 2 #higher stealth = higher chance of escaping

                if outcome > 10:
                    print("\nYou make a successful escape! Unfortunately, you lost 5 HP from a mini heart attack.")
                    playerStats["HP"] -= 5
                    print("\nYour stats: " + " | ".join("{}: {}".format(stat, value) for stat, value in playerStats.items()), "\n", sep = "")

                else:
                    randomGold = goldNum()

                    if randomGold > playerStats["Gold"]:
                        randomGold = playerStats["Gold"]

                    playerStats["Gold"] -= randomGold
                    print(f"\nUnfortunately, you tripped and fell when you tried running away. You have lost {randomGold} gold and 10 HP.")
                    playerStats["HP"] -= 10

                    #check HP
                    checkHP(playerStats)

#-----------------------trap------------------------
#trap for the trap encounter
def dodgeTrap(playerStats):
    print("Oh no! You've stepped into a trap and arrows are flying at you! You'll lose 10 HP if you do nothing.")
    print("You could take more damage if you don't try to dodge it, but it's a 50% chance it will work!")
    choice = input("Would you like to try and dodge the arrows? (Y/N) ").strip().lower()

    #check choice
    while choice != "y" and choice != "n":
        choice = input("Please enter Y or N for your choice. ").strip().lower()

    if choice == "y":
        outcome = luckNum() #new random number for luck

        if playerStats["Stealth"] > 10:
            outcome += 2

        if outcome > 10:
            print("\nYou dodge successfully! Unfortunately, you still lost 5 HP.")
            playerStats["HP"] -= 5

            #check HP
            if playerStats["HP"] <= 0:
                return

            else:
                print("\nYou continue on your adventure.")
                print("\nYour stats: " + " | ".join("{}: {}".format(stat, value) for stat, value in playerStats.items()), "\n", sep = "")

        else:
            print("\nYou weren't fast enough and got hit with more arrows, you have lost 15 HP.")
            playerStats["HP"] -= 15

            #check HP
            checkHP(playerStats)

    else:
        print("\nYou didn't try to dodge the arrows and lost 10 HP.")
        playerStats["HP"] -= 10

        #check HP
        checkHP(playerStats)

#-------------------merchant-----------------------------
#items for the player to purchase to increase statistics using gold for merchant encounter
def findMerchant(playerStats, playerItems): 
    print("You've stumbled upon a wandering merchant! They're selling multiple items for gold.")

    #checks if inventory has 3 or more items
    if len(playerItems) >= 4:
        print("\nYour inventory is full. You can't buy anything.")
        print("\nYou continue on your adventure.")
        print("\nYour stats: " + " | ".join("{}: {}".format(stat, value) for stat, value in playerStats.items()), "\n", sep = "")
        return

    if playerStats["Gold"] < 5:
        print("\nYou do not have enough gold for any items. You can't buy anything.\n")
        return

    choice = input("Would you like to browse their items for sale? (Y/N) ").strip().lower()

    #check choice
    while choice != "y" and choice != "n":
        choice = input("Please enter Y or N for your choice. ").strip().lower()

    if choice == "n":
        print("\nYou walk past the merchant.")
        print("\nYour stats: " + " | ".join("{}: {}".format(stat, value) for stat, value in playerStats.items()), "\n", sep = "")
        return

    while True:
        print("\nHere are the items for sale:")
        print("1. Renovation Spell - +2 Attack | 5 Gold")
        print("2. Large Health Potion - 30 HP | 7 Gold")
        print("3. Enchanted Armor - +10 HP | 12 Gold")
        print("4. Leave the wandering merchant's shop.\n")
        print(f"HP: {playerStats["HP"]} | Attack: {playerStats["Attack"]} | Gold: {playerStats["Gold"]} | Inventory: {playerItems}")

    #try/except for ValueError
        try:
            #checks if inventory has 4 or more items
            if len(playerItems) >= 4:
                print("\nYour inventory is full. You can't buy anything.\n")
                return

            if playerStats["Gold"] < 5:
                print("\nYou do not have enough gold for any items. You can't buy anything.\n")
                return

            purchase = int(input("Enter 1, 2, 3, or 4 for their corresponding actions. "))

            if purchase == 1: #renovation spell

            #checks if item is already applied
                if "renovation spell" in playerItems or "enchantment book" in playerItems:
                    print("\nYou already have an upgraded weapon. You cannot purchase the spell.\n")

                elif playerStats["Gold"] >= 5:
                    print("\nYou've purchased a renovation spell! Your attack has increased by 2.")
                    playerStats["Attack"] +=2
                    playerStats["Gold"] -= 5
                    playerItems.append("renovation spell")
                    print(f"\nYour new attack: {playerStats["Attack"]}")

                else:
                    print("\nYou don't have enough gold to purchase this item.")
 
            elif purchase == 2: #potion

                if "large potion" in playerItems:
                    print("\nYou already have a large health potion! You cannot purchase another one.")

                elif playerStats["Gold"] >= 7:
                    print("\nYou've purchased the large health potion! It is in your inventory.")
                    playerStats["Gold"] -= 7
                    playerItems.append("large potion")
                        
                else:
                    print("\nYou don't have enough gold to purchase this item.")

            elif purchase == 3: #armor

            #checks if item is already applied
                if "armor" in playerItems:
                    print("\nYou already own enchanted armor.")

                elif playerStats["Gold"] >= 12:
                    print("\nYou've purchased the enchanted armor! Your HP has increased by 10.")
                    playerStats["HP"] += 10
                    playerStats["Gold"] -= 12
                    playerItems.append("armor")
                    print(f"\nYour new HP: {playerStats["HP"]}")

                else:
                    print("\nYou don't have enough gold to purchase this item.\n")

            elif purchase == 4:
                print("\nYou leave the merchant's shop and continue on your adventure.")
                print("\nYour stats: " + " | ".join("{}: {}".format(stat, value) for stat, value in playerStats.items()), "\n", sep = "")
                return

        except ValueError:
            print("Please enter a number between 1 and 4.")

#--------------------enemy generator---------------------------
#enemy classes
def enemyClasses():
    enemies = {
    "Spirit" : lambda: {"HP": 50, "Attack": 5},
    "Orc" : lambda: {"HP": 100, "Attack": 15},
    "Goblin" : lambda: {"HP": 75, "Attack": 10}    
    }

    return enemies

#randomly choose enemy
def enemyGenerator(enemies): 
    enemyClass = random.choice(list(enemies))
    enemyStats = enemies[enemyClass]()
    copyStats = enemies[enemyClass]()

    return enemyClass, enemyStats, copyStats

#--------------------player health---------------------
#prevents hp from going over its max
def heal(playerClass, playerStats, playerItems, maxHP, possibleItems):

#update HP
    if "armor" in playerItems:
        maxHP += 10

    print("\nYour inventory:")

    if "small potion" in playerItems:
        print(f"{[key for key in possibleItems.keys()][0]}: {[value for value in possibleItems.values()][0]} HP")        

    if "medium potion" in playerItems:
        print(f"{[key for key in possibleItems.keys()][1]}: {[value for value in possibleItems.values()][1]} HP")          

    if "large potion" in playerItems:
        print(f"{[key for key in possibleItems.keys()][2]}: {[value for value in possibleItems.values()][2]} HP")           
            
    select = input("Enter the name of an item to use it. ").lower()

    #failsafe/easier way to use item
        #m, a, l, e
    smallLetters = "sS"
    mediumLetters = "diuDIU"
    largeLetters = "rgRG"

    if any(x in smallLetters for x in select):
        select = "Small Health Potion"

    elif any(x in mediumLetters for x in select):
        select = "Medium Health Potion"

    elif any(x in largeLetters for x in select):
        select = "Large Health Potion"

    if select == "Small Health Potion" and "small potion" in playerItems:
        if select in possibleItems:
            playerStats["HP"] += possibleItems["Small Health Potion"]
            playerItems.remove("small potion")

            if playerStats["HP"] <= maxHP:
                gained = possibleItems["Small Health Potion"]

            else:
                leftover = maxHP - playerStats["HP"] + possibleItems["Small Health Potion"]
                gained = possibleItems["Small Health Potion"] - leftover

            print(f"\nYou used a {[key for key in possibleItems.keys()][0].strip().lower()} and regained {gained} HP.\n")

    elif select == "Medium Health Potion" and "medium potion" in playerItems:
        if select in possibleItems:
            playerStats["HP"] += possibleItems["Medium Health Potion"]
            playerItems.remove("medium potion")
            
            if playerStats["HP"] <= maxHP:
                gained = possibleItems["Medium Health Potion"]

            else:
                leftover = maxHP - playerStats["HP"] + possibleItems["Medium Health Potion"]
                gained = possibleItems["Medium Health Potion"] - leftover

            print(f"\nYou used a {[key for key in possibleItems.keys()][1].strip().lower()} and regained {gained} HP.\n")

    elif select == "Large Health Potion" and "large potion" in playerItems:
        if select in possibleItems:
            playerStats["HP"] += possibleItems["Large Health Potion"]
            playerItems.remove("large potion")

            if playerStats["HP"] <= maxHP:
                gained = possibleItems["Large Health Potion"]

            else:
                leftover = maxHP - playerStats["HP"] + possibleItems["Large Health Potion"]
                gained = possibleItems["Large Health Potion"] - leftover

            print(f"\nYou used a {[key for key in possibleItems.keys()][2].strip().lower()} and regained {gained} HP.\n")

    else:
            print("\nYou don't have that item.\n")

    if playerClass == "Warrior":
        if playerStats["HP"] > maxHP:
            playerStats["HP"] = maxHP

    elif playerClass == "Mage":
        if playerStats["HP"] > maxHP:
            playerStats["HP"] = maxHP

    elif playerClass == "Rogue":
        if playerStats["HP"] > maxHP:
            playerStats["HP"] = maxHP

#--------------------no hp--------------------------
def checkHP(playerStats):
    if playerStats["HP"] <= 0:
        return

    else:
        print("\nYou continue on your adventure.")
        print("\nYour stats: " + " | ".join("{}: {}".format(stat, value) for stat, value in playerStats.items()), "\n", sep = "")

#--------------------special move player--------------------
#special attack moves for player classes
def specialPlayer(playerClass, playerStats, enemyClass, enemyStats):

    if playerClass == "Mage":
        print(f"\nYou cast a strong spell to do 2 extra damage!\n")
        enemyStats["HP"] -= playerStats["Attack"] + 2

    elif playerClass == "Rogue":
        print(f"\nYou sneak up behind the {enemyClass.strip().lower()} and slash them with your dagger to do 2 extra damage!\n")
        enemyStats["HP"] -= playerStats["Attack"] + 2 

#-----------------special move enemy-----------------------
#special dodge moves for enemy classes
def specialEnemy(enemyClass):
    if enemyClass == "Spirit":
        print(f"\nYour attack phases through the {enemyClass.strip().lower()}!\n")

    elif enemyClass == "Goblin":
        print(f"\nThe {enemyClass.strip().lower()} quickly dodges your attack!")

#-----------------------enemy fight---------------------------
#fight for enemy encounter
def monsterFight(playerClass, playerStats, playerItems, possibleItems, enemyClass, enemyStats, maxHP, copyStats): 
    vowels = "AEIOUaeiou"
    article = "An" if enemyClass[0] in vowels else "A"
    if enemyClass == "Spirit":
        print(f"{article} {enemyClass.strip().lower()} has appeared and tries to attack you!\n")
    elif enemyClass == "Orc":
        print(f"{article} {enemyClass.strip().lower()} has ambushed you from around a corner with their club!\n")
    elif enemyClass == "Goblin":
        print(f"{article} {enemyClass.strip().lower()} has jumped out from the shadows and tries to attack you!\n")
    
    while enemyStats["HP"] > 0 and playerStats["HP"] > 0:
        print(f"Enemy Attack: {enemyStats["Attack"]} | Your Attack: {playerStats["Attack"]}")
        print(f"Enemy HP: {enemyStats["HP"]} | Your HP: {playerStats["HP"]}")

        choice = input("\nWhat would you like to do? (Attack, Dodge, Run, or Item): ").strip().lower()
        chance = luckNum() #random number for luck

#failsafe/easier way to use move
    #letters in all of them: t, e
        attackLetters = "ackACK"
        dodgeLetters = "dogDOG"
        runLetters = "runRUN"
        itemLetters = "imIM"

        if any(x in attackLetters for x in choice):
            choice = "attack"
        
        elif any(x in dodgeLetters for x in choice):
            choice = "dodge"

        elif any(x in runLetters for x in choice):
            choice = "run"

        elif any(x in itemLetters for x in choice):
            choice = "item"

        if choice == "attack": #attack
            
            if chance >= 19: #mage and rogue special attack
                if playerClass != "Warrior":
                    specialPlayer(playerClass, playerStats, enemyClass, enemyStats)
                else:
                    print("\nCritical hit! You did 2 more damage than normal!\n")
                    crit = playerStats["Attack"] + 2
                    enemyStats["HP"] -= crit
             
            elif chance > 17: #crit hit
                print("\nCritical hit! You did 2 more damage than normal!\n")
                crit = playerStats["Attack"] + 2
                enemyStats["HP"] -= crit
            
            elif chance > 9: #normal hit
                print(f"\nYou hit the {enemyClass.strip().lower()}!\n")
                enemyStats["HP"] -= playerStats["Attack"]
            
            else:
                print("\nYou moved to attack, but you missed!\n")
                if chance < 6: #normal counterattack
                    print(f"The {enemyClass.strip().lower()} counterattacked! You took {enemyStats["Attack"]} damage.\n")
                    playerStats["HP"] -= enemyStats["Attack"]

                elif chance < 4: #crit attack from enemy
                    crit = enemyStats["Attack"] + 2
                    print(f"The {enemyClass.strip().lower()} counterattacked with a critical hit! You took {crit} damage.\n")

                elif chance < 3: #warrior special move, negates damage
                    if playerClass == "Warrior":
                        print(f"The {enemyClass.strip().lower()} counterattacked!")
                        print(f"You use your shield and negate all damage!\n")
                
                elif chance <= 2:
                    if enemyClass == "Orc":
                        print(f"\nThe {enemyClass.strip().lower()} counterattacked and slams their club down! It does 2 extra damage.")
                        playerStats["HP"] -= enemyStats["Attack"] + 2
                    
                    else:
                        specialEnemy(enemyClass) #spirit and goblin special move (dodge)
                
                #check HP
                if playerStats["HP"] <= 0:
                    print("You have been defeated.")
                    return
        
        elif choice == "dodge": #dodge
            if chance > 11:
                print("\nYou successfully dodged the attack!\n")
            else:
                if chance > 6: #normal failed dodge
                    print("\nYou failed to dodge and took damage.\n")
                    playerStats["HP"] -= enemyStats["Attack"]
                
                elif chance > 3:
                    print("\nYou failed to dodge.") #failed dodge + orc extra dmg if enemy
                    if enemyClass == "Orc":
                        print(f"\nThe {enemyClass.strip().lower()} slams their club down! It does 2 extra damage.")
                        playerStats["HP"] -= enemyStats["Attack"] + 2
                
                else: #warrior special move, negates damage
                    if playerClass == "Warrior":
                        print("\nYou failed to dodge..")
                        print(f"But you use your shield and negate all damage!\n")

            #check HP
                if playerStats["HP"] <= 0:
                    print("\nYou have been defeated.")
                    return

        elif choice == "run": #run
            if chance == 1:
                print("\nYou sucessfully ran away!\n")
                if playerStats["HP"] < maxHP:
                    print("You're hurt, but at least you made it out alive.")
                return
            else:
                print("\nYou failed to run away and took 5 damage.\n")
                playerStats["HP"] -= 5

                if playerStats["HP"] <= 0:
                    print("You have been defeated.")
                    return

        elif choice == "item": #item
            if "small potion" not in playerItems and "medium potion" not in playerItems and "large potion" not in playerItems:
                print("\nYou have no items.\n")
            else:
                heal(playerClass, playerStats, playerItems, maxHP, possibleItems)

        else:
            print("Invalid action.\n")

    #checks if HP is 0 or less for defeat message
    if playerStats["HP"] <= 0:
        print("You have been defeated.")
        return

    else:
        print(f"Congratulations! You defeated the {enemyClass.strip().lower()}!\n")
        #reset enemy HP
        enemyStats["HP"] = copyStats["HP"]

#----------------------dragon fight------------------
#dragon fight
def dragonFight(playerClass, playerStats, playerItems, possibleItems, maxHP): 
    print("\nYou open the door and are faced with the sight of a giant dragon on heaps of gold.")
    print("It is not happy that it has been disturbed and tries to attack you!\n")

    bossStats = {"HP": 150, "Attack": 20}
    
    while bossStats["HP"] > 0 and playerStats["HP"] > 0:
        print(f"Enemy Attack: {bossStats["Attack"]} | Your Attack: {playerStats["Attack"]}")
        print(f"Enemy HP: {bossStats["HP"]} | Your HP: {playerStats["HP"]}")

        choice = input("\nWhat would you like to do? (Attack, Dodge, or Item): ").strip().lower()
        chance = luckNum() #random number for luck

#failsafe/easier way to use move
    #letters in all of them: t, e
        attackLetters = "ackACK"
        dodgeLetters = "dogDOG"
        itemLetters = "imIM"

        if any(x in attackLetters for x in choice):
            choice = "attack"
        
        elif any(x in dodgeLetters for x in choice):
            choice = "dodge"

        elif any(x in itemLetters for x in choice):
            choice = "item"

        if choice == "attack": #attack
            
            if chance >= 19: #mage and rogue special attack
                if playerClass == "Mage":
                    print(f"\nYou cast a strong spell to do 2 extra damage!\n")
                    bossStats["HP"] -= bossStats["Attack"] + 2

                elif playerClass == "Rogue":
                    print(f"\nYou sneak up behind the dragon and slash them with your dagger to do 2 extra damage!\n")
                    bossStats["HP"] -= playerStats["Attack"] + 2 
                
                elif playerClass == "Warrior":
                    print("\nCritical hit! You did 2 more damage than normal!\n")
                    crit = playerStats["Attack"] + 2
                    bossStats["HP"] -= crit
             
            elif chance > 17: #crit hit
                print("\nCritical hit! You did 2 more damage than normal!\n")
                crit = playerStats["Attack"] + 2
                bossStats["HP"] -= crit
            
            elif chance > 9: #normal hit
                print(f"\nYou hit the dragon!\n")
                bossStats["HP"] -= playerStats["Attack"]
            
            else:
                print("\nYou moved to attack, but you missed!\n")
                if chance < 6: #normal counterattack
                    print(f"The dragon counterattacked! You took {bossStats["Attack"]} damage.\n")
                    playerStats["HP"] -= bossStats["Attack"]

                elif chance < 4: #crit attack from enemy
                    crit = bossStats["Attack"] + 2
                    print(f"The dragon counterattacked with a critical hit! You took {crit} damage.\n")

                elif chance < 3: #warrior special move, negates damage
                    if playerClass == "Warrior":
                        print(f"The dragon counterattacked!")
                        print(f"You use your shield and negate all damage!\n")
                
                #check HP
                if playerStats["HP"] <= 0:
                    print("You have been defeated.")
                    return
        
        elif choice == "dodge": #dodge
            if chance > 11:
                print("\nYou successfully dodged the attack!\n")
            else:
                if chance > 6: #normal failed dodge
                    print("\nYou failed to dodge and took damage.\n")
                    playerStats["HP"] -= bossStats["Attack"]
                
                elif chance > 3: #warrior special move, negates damage
                    if playerClass == "Warrior":
                        print("\nYou failed to dodge..")
                        print(f"But you use your shield and negate all damage!\n")

            #check HP
                if playerStats["HP"] <= 0:
                    print("You have been defeated. Your curiosity got the best of you.\nBetter luck next time!")
                    return

        elif choice == "item": #item
            if "small potion" not in playerItems and "medium potion" not in playerItems and "large potion" not in playerItems:
                print("\nYou have no items.\n")
            else:
                heal(playerClass, playerStats, playerItems, maxHP, possibleItems)

        else:
            print("Invalid action.\n")

    #checks if HP is 0 or less for defeat message
    if playerStats["HP"] <= 0:
        print("You have been defeated. Your curiosity got the best of you.\nBetter luck next time!")
        return

    else:
        print(f"Congratulations! You defeated the dragon! You get to keep the treasure!\n")
        treasure = playerStats["Gold"] + 500
        print(f"You've gained 500 gold! You leave the temple with {treasure} gold.")

#-------------------------random event----------------------
#function for random events to take place as well as deciding the outcome of the game 
def randomEvent(playerClass, playerStats, playerItems, possibleItems, enemyClass, enemyStats, maxHP, copyStats):   
    steps = stepNum() #random number of steps (4-6) until end of temple is reached
    stepsTaken = 0
    count = 1 #to stop merchant from showing up twice in a row
    
    while stepsTaken < steps:
        
    #checks HP
        if playerStats["HP"] <= 0:
            print("0 HP remaining, game over!")
            return

        else:
            fate = luckNum() #random number for luck

            if fate < 5:
                if playerStats["Gold"] < 5 or count >= 1:
                    while fate < 5:
                        fate = luckNum() #new number
                    if count >= 1:
                        count = 0
            
            if playerStats["Stealth"] >= 10: #higher stealth = less chance of trap
                fate -= 1;
 
            if fate > 19: #dodge trap
               dodgeTrap(playerStats)

            elif fate >= 17: #monster fight
               monsterFight(playerClass, playerStats, playerItems, possibleItems, enemyClass, enemyStats, maxHP, copyStats)

            elif fate >= 12: #puzzle
               solvePuzzle(playerStats)

            elif fate >= 5: #treasure
                treasureDiscovery(playerStats, playerItems, possibleItems)

            else: #merchant
                findMerchant(playerStats, playerItems)
                count += 1

            stepsTaken += 1

    #checks HP and gives defeat message
    if playerStats["HP"] <= 0:
        print("You were so close to the end of the temple, but you have no HP. Better luck next time!")   

    #gives victory message
    else:
        print("Congratulations! You've reached the end of the temple!\n")

        print("To your left is a hole in the wall with a rope attached. To your right is a closed door.")
        print("It is rumored that what is beyond that door are treasures beyond your imagination.")
        print("You can leave through the hole or you can open the door.\n")
        choice = input("Would you like to go left or right? (L/R) ").strip().lower()

        #check choice
        while choice != "l" and choice != "r":
            choice = input("Please enter L or R for your choice. ").strip().lower()

        if choice == "r":
            dragonFight(playerClass, playerStats, playerItems, possibleItems, maxHP)

        else:
            print("You decide to climb down the convenient rope and leave, never knowing if the rumors are true.")
#-----------------------main-------------------
#main
def main():
    print("Hello player! Time to begin your adventure in this temple! Every step you take is random, so good luck!\n")

    classes = getClasses() #classes
    playerClass, playerStats, playerItems, possibleItems, maxHP = selectClass(classes) #player information

    enemies = enemyClasses()
    enemyClass, enemyStats, copyStats = enemyGenerator(enemies)

    randomEvent(playerClass, playerStats, playerItems, possibleItems, enemyClass, enemyStats, maxHP, copyStats) #random encounters + rest of game

main()


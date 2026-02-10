import random
gold = 10
sword = True
# Start
print("? : Wake up, Wake up now!")
print("Will you wake up ? (y/n)")
wake = str(input())
if wake == "y" :
    print("? : Thank god you woke up")
    cont = True
else :
    print("? : WAKEEEEEEE UPPPPP")
    
if cont == True :
    print("? : Alright so, long story short, you passed out and now you're here, just follow my lead and you'll be fine")
    print("? : I'll give you a quest, and try to finish it.")
    print("Do you accept ? (y/n)")
    questacc = str(input())
    if questacc == "y" :
        print("Quest I : Kill 3 Slimes 0/3")
        print("[You set out into the wild forest]")
        quest = 0
    else :
        print("Alright bro, just go to sleep atp")

# Start Combat

while quest <= 3 :
 print("[... Walking]")
 print("[You bumped into a wild slime!]")
 print("[Battle Start!]")
 health = 6
 healthSlime = 9
 coin = ["Heads", "Tails", "Heads", "Tails"]
 start = True
 while start == True :
     print("Flip the coin! (y/n)")
     flipcoin = str(input())
     if flipcoin == "y" : 
      flip = random.choice(coin)
     else :
         print("So.. Now what ?")
     if flip == "Heads" :
         healthSlime -= 3
         print("You hit for 3 damage")
         print("[HEALTH =", health, "]")
         print("[ENEMY HEALTH =", healthSlime,"]")
         print("[........]")
     else :
         health -= 2
         print("You got hit for 2 damage")
         print("[HEALTH =", health, "]")
         print("[ENEMY HEALTH =", healthSlime,"]")
         print("[........]")
     if health <= 1 :
         print("[YOU DIED TO A SLIME]")
         print("[KILL ", quest, "/3 SLIMES]")
         glost = 5
         if gold == 0 :
             glost = 0
         gold -= glost
         print("[YOU LOST",glost,"GOLD]" )
         print("[GOLD = ", gold,"]")            
         print("[RESPAWNING...]")
         print("[........]")
         break
     if healthSlime <= 1 :
         print("[YOU KILLED A SLIME]")
         quest += 1
         print("[KILL ", quest, "/3 SLIMES]")
         gearned = 5
         gold += gearned
         print("[YOU OBTAINED", gearned, "GOLD]")
         print("[GOLD =", gold,"]")
         print("[........]")
         break 
 if quest == 3 :
  print("[........]")
  print("[QUEST FINISHED]")
  gold += 20
  print("[YOU EARNED 20 GOLD]")
  print("[GOLD =", gold,"]")
  print("[YOUR RUSTY SWORD BROKE]")
  sword = False
  start = False
  break

# Shop System Maybe ??
print("Thats a shame, my sword broke...")
print("Guess ill get a new one")
print("[You set out to the village]")
print("[You found a weaponsmith]")
print("WS : Weapons and armor for the warriors!")

print("[GOLD =", gold, "]")
catalogue = ["Sword", "Chestplate","Helmet","Boots","Shield"]
cataloguePrice = {
    "Sword" : 5,
    "Chestplate" : 30,
    "Helmet" : 10,
    "Boots" : 5,
    "Shield" : 15,
}
print(catalogue)
print("Pick what you want to buy, 1 to 5, only one item at a time.")
selection = int(input())

if selection == 1 :
    print("That would be", cataloguePrice["Sword"], "Gold")
    print("Would you like to buy it ? (y/n)")
    buy = str(input())
    if buy  == "y" or "yes" :
     gold -= cataloguePrice["Sword"]
     print("[YOU BOUGHT A SWORD]")
     print("[GOLD =", gold, "]")
    else : 
     print("WS : Alright, thanks for stopping by")
elif selection == 2 :
    print("That would be", cataloguePrice["Chestplate"], "Gold")
    print("Would you like to buy it ? (y/n)")
    buy = str(input())
    if buy  == "y" or "yes" :
     gold -= cataloguePrice["Chestplate"]
     print("[YOU BOUGHT A CHESTPLATE]")
     print("[GOLD =", gold, "]")
    else : 
     print("WS : Alright, thanks for stopping by")
elif selection == 3 :
    print("That would be", cataloguePrice["Helmet"], "Gold")
    print("Would you like to buy it ? (y/n)")
    buy = str(input())
    if buy  == "y" or "yes" :
     gold -= cataloguePrice["Helmet"]
     print("[YOU BOUGHT A HELMET]")
     print("[GOLD =", gold, "]")
    else : 
     print("WS : Alright, thanks for stopping by")
elif selection == 4 :
    print("That would be", cataloguePrice["Boots"], "Gold")
    print("Would you like to buy it ? (y/n)")
    buy = str(input())
    if buy  == "y" or "yes" :
     gold -= cataloguePrice["Boots"]
     print("[YOU BOUGHT SOME BOOTS]")
     print("[GOLD =", gold, "]")
    else : 
     print("WS : Alright, thanks for stopping by")
elif selection == 5 :
    print("That would be", cataloguePrice["Shield"], "Gold")
    print("Would you like to buy it ? (y/n)")
    buy = str(input())
    if buy  == "y" or "yes" :
     gold -= cataloguePrice["Shield"]
     print("[YOU BOUGHT A SHIELD]")
     print("[GOLD =", gold, "]")
     print("WS : Would you like to buy anything else ?")
    else : 
     print("WS : Alright, thanks for stopping by")
else :
    print("Looks like thats not available yet")

print("Do you want to buy anything else ? (y/n)")
buymore = str(input())
if buymore == "y" :
    buys = True
else :
    buys = False

if buys == True : 
    print("[GOLD =", gold, "]")
catalogue = ["Sword", "Chestplate","Helmet","Boots","Shield"]
cataloguePrice = {
    "Sword" : 5,
    "Chestplate" : 30,
    "Helmet" : 10,
    "Boots" : 5,
    "Shield" : 15,
}
print(catalogue)
print("Pick what you want to buy, 1 to 5, only one item at a time.")
selection = int(input())

if selection == 1 :
    print("That would be", cataloguePrice["Sword"], "Gold")
    print("Would you like to buy it ? (y/n)")
    buy = str(input())
    if buy  == "y" or "yes" :
     gold -= cataloguePrice["Sword"]
     print("[YOU BOUGHT A SWORD]")
     print("[GOLD =", gold, "]")
    else : 
     print("WS : Alright, thanks for stopping by")
elif selection == 2 :
    print("That would be", cataloguePrice["Chestplate"], "Gold")
    print("Would you like to buy it ? (y/n)")
    buy = str(input())
    if buy  == "y" or "yes" :
     gold -= cataloguePrice["Chestplate"]
     print("[YOU BOUGHT A CHESTPLATE]")
     print("[GOLD =", gold, "]")
    else : 
     print("WS : Alright, thanks for stopping by")
elif selection == 3 :
    print("That would be", cataloguePrice["Helmet"], "Gold")
    print("Would you like to buy it ? (y/n)")
    buy = str(input())
    if buy  == "y" or "yes" :
     gold -= cataloguePrice["Helmet"]
     print("[YOU BOUGHT A HELMET]")
     print("[GOLD =", gold, "]")
    else : 
     print("WS : Alright, thanks for stopping by")
elif selection == 4 :
    print("That would be", cataloguePrice["Boots"], "Gold")
    print("Would you like to buy it ? (y/n)")
    buy = str(input())
    if buy  == "y" or "yes" :
     gold -= cataloguePrice["Boots"]
     print("[YOU BOUGHT SOME BOOTS]")
     print("[GOLD =", gold, "]")
    else : 
     print("WS : Alright, thanks for stopping by")
elif selection == 5 :
    print("That would be", cataloguePrice["Shield"], "Gold")
    print("Would you like to buy it ? (y/n)")
    buy = str(input())
    if buy  == "y" or "yes" :
     gold -= cataloguePrice["Shield"]
     print("[YOU BOUGHT A SHIELD]")
     print("[GOLD =", gold, "]")
    else : 
     print("WS : Alright, thanks for stopping by")
else :
    print("Looks like thats not available yet")

print("WS : Alright i've reached my daily quota, closing up shop.")
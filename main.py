from magic import playingcards as p
from colorama import init, Fore, Style
import random
def valueChecker(cardVal):
  if cardVal >=2 and cardVal <= 10:
    return cardVal
  elif cardVal >= 10:
    return 10  
  elif cardVal == 1:
    AceNum = 0
    while AceNum != 1 or AceNum != 11:
      AceNum = "fdgs"
      while type(AceNum) != int:
        try:
          print("Number for a ace is 1 or 11")
          AceNum = int(input("What number do you what the ace to be "))#ask if ace is worth 1 or 11
        except:
          print("Sorry - improper input")
      if AceNum == 1:
        return 1  
      elif AceNum == 11:
        return 11
def botvalueChecker(cardVal):
  choice_value = random.randint(0, 1)
  if cardVal >=2 and cardVal <= 10:
    return cardVal
  elif cardVal >= 10:
    return 10  
  elif cardVal == 1:
     AceNum = 0
  while AceNum != 1 or AceNum != 11:

     if choice_value == 0:
        return 1  
     elif choice_value == 1:
       return 11

myDeck = p.Deck()
myDeck.shuffle()
print(len(myDeck))

BigHand = 2
playerHandTot = 0

botHandTot = 0
botHand = 2

myHand = []
for i in range(BigHand):
  draw = myDeck.draw_card() #picks a card from the deck to put in the player's hand 
  myHand.append(draw)
for i in range(len(myHand)):
    print(myHand[i]) #I can't spell lol 
for i in range(len(myHand)):
  print(myHand[i].img)
  playerHandTot += valueChecker(myHand[i].value)
print(f"The value is {playerHandTot}") #I can't spell lol 

DealerHandTot = 0
mybotHand = []
for i in range(botHand):
  draw = myDeck.draw_card() #picks a card from the deck to put in the player's hand 
  mybotHand.append(draw)
  
for i in range(len(mybotHand)):
  DealerHandTot += botvalueChecker(mybotHand[i].value)
  
print(f"\033[0;32m")
print(f"Dealer hand")
print(mybotHand[i].img)
print("\033[0m")

hitcont = 0
hitOrstay = ''
if playerHandTot <= 20:
  while hitOrstay.lower() != "stay":
    hitOrstay = str(input("Hit or Stay? "))
    if hitOrstay.lower() == "hit":
      hitcont +=1
      draw = myDeck.draw_card() #picks a card from the deck to put in the player's hand 
      myHand.append(draw)
      playerHandTot += valueChecker(draw.value)
      print(f"The value is {playerHandTot}")
      print(mybotHand[i].img)
      if playerHandTot >= 22:
        print("YOU HAVE HIT BUST")
        break
if DealerHandTot <= 16:
  draw = myDeck.draw_card()
  mybotHand.append(draw)
  DealerHandTot += botvalueChecker(mybotHand[i].value)

print(f"The value is {playerHandTot}")
for i in range(len(myHand)):
  print(myHand[i].img)
 
print(f"\033[0;32m")
print(f"Dealer hand value is {DealerHandTot}")
for i in range(len(mybotHand)):
  print(f"\033[0;32m{mybotHand[i].img}")
  print("\033[0m")
print("\033[0m")

if playerHandTot < 22:
  if DealerHandTot > playerHandTot and DealerHandTot < 22:
    print("Comnputer wins")
  elif playerHandTot == 21 and hitcont < 0:
    print("BlackJack")
  elif DealerHandTot > 21:
    print("Computer Busts, Player wins")
  elif DealerHandTot < playerHandTot and playerHandTot < 22:
    print("Player wins")
else:
  print("Player busts")
  

import time
import random
class Player:
  def __init__(self, name, age, cardhand = [], score = None, playBOOL = False):
    self.name = name
    self.age = age
    self.cardhand = cardhand
    self.score = score
    self.playBOOL = playBOOL
  def __str__(self):
    return f"Player Name: {self.name} | age: {self.age}" # | score: {self.score}
  def __repr__(self):
    return self.__str__()
  def playerinsert(playerlist, playersinround):
    while True:
      for player in playerlist:
        if player.playBOOL == True:
          playersinround.append(player)
        else:
          playersinround.remove(player)
  
class Card:
  def __init__(self, value, suite):
    self.value = value
    self.suite = suite
  def __str__(self):
    return f"{self.value} of {self.suite}"
  def __repr__(self):
    return self.__str__()
  @staticmethod
  def printdeck(deck):
    for item in deck:
      print(item)
    return "deck printed"
  @staticmethod
  def shuffle(deck):
    deck = random.shuffle(deck)
    return deck

suites = ["Diamonds", "Hearts", "Clubs", "Spades"]
values = ["2", "3", "4", "5", "6", "7", "8", "9", "10", "Jack", "Queen", "King", "Ace"]
valuemap = {"2": 2, "3": 3, "4":4, "5":5, "6": 6, "7": 7, "8":8, "9": 9, "10": 10, "Jack": 11, "Queen": 12, "King": 13, "Ace": 14}
deck = [Card(v, s) for v in values for s in suites]

player1 = Player("Snudge", 16)
player2 = Player("Bob", 9)
player3 = Player("Theo", 9)
player4 = Player("Griffta", 58)
#player5 = Player("Mother", 55)
#player6 = Player("Davis", 22)
playerlist = [player1, player2, player3, player4] #eventually fix to use playBOOL to insert players into playerlist

def tothedealersleft(listofplayers):
  x = listofplayers[0]
  listofplayers.remove(listofplayers[0])
  listofplayers.append(x)
  print("players shuffled once to the left")
  return

def deal(player, numcards = 5 ):
  dealtcardz = []
  for i in range(numcards):
    newcard = random.choice(deck)
    deck.remove(newcard)
    dealtcardz.append(newcard)
  print(f"{player.name} has been dealt {numcards} cards")
  player.cardhand = dealtcardz
def alldeal(playerlist):
  for player in playerlist:
    deal(player)
    time.sleep(.15)
  return

def drawdiscard(player):
  count = 0
  while True:
    count +=1 ; print("--------------------")                                           # newline and counter (within while loop)
    print(f"{player.name} has the following cards... {player.cardhand}")
    drawncard = random.choice(deck)
    print(f"the card drawn from the top of the pack is {drawncard}")
    deck.remove(drawncard)                                                              #drawn card shown and removed from deck
    keepcard = str(input("Would you like to keep this card? y/n "))
    if keepcard.lower() == "y":                                                         #keepcard question
      discard = int(input("Which card would you like to discard? (1 to 5) "))
      if 1 <= discard <= 5:
          player.cardhand.remove(player.cardhand[discard - 1])
          player.cardhand.append(drawncard)
      else:
        print("Error - invalid input")
    else:
      print("discarded")
    if count < 3:                                                                       # makes sure player gets 3 attempts of draw/discard then return to game
      redraw = str(input("Would you like to draw again?"))
      if redraw.lower() == "n":
        break
      else:
        continue
    elif count == 3:
      break
    else:
      continue

def handeval(cardhand): # royalflush(10-A + samesuite), straight flush(5 consec + samesuite), 4 akind, full house, flush(samesuite), straight (5 consec), 3 akind, 2 pair, 1 pair, highcard
  pass


def handbreakdown(cardhand):    #moves the values and suites of a cardhand into two lists --- could use as a decorator?
   global sweetlist; global cvallist; global cvallmapped
   sweetlist: list[str] = [card.suite for card in cardhand]    #suites of players hand put into a list                                        
   cvallist:list[str] = [card.value for card in cardhand] #values of a players hand put into a list
   cvallmapped:list[int] = [valuemap[card.value] for card in cardhand]
   return

def handbreakdecorator(base_fn):    #moves the values and suites of a cardhand into two lists --- could use as a decorator?
  def enhanced_fn(cardhand, *args, **kwargs):
    global cvallist; global sweetlist
    sweetlist:list [str] = [card.suite for card in cardhand]    #suites of players hand put into a list                                        
    cvallist:list [str] = [card.value for card in cardhand] #values of a players hand put into a list
    cvallmapped:list[int] = [valuemap[card.value] for card in cardhand]
    result = base_fn(cardhand, *args, **kwargs)
    return result
  return enhanced_fn
    
def lenvaluate(cardhand):
  setvallist = set(cvallist)
  if len(setvallist) != len(cvallist): #question to decide if hand is part of 4 akind/ 3akind type family
    print("4 akind 3 akind 2 pair etc")
    print(len(setvallist), len(cvallist))
    if len(setvallist) == 4:
      print("pair")
  else:
    print("no duplicates")


def flushchecker(cardhand): #run straight flush check and royal flush check ---- then break
  flushbool = False
  print(set(sweetlist))
  if len(set(sweetlist)) == 1:
    print("That's a Flush! - all cards of the same suite... rank 5")
    print("----------------") 
    print("----------------") 
    flushbool == True
    return flushbool
  else:        
    print("no flush")

@handbreakdown
def strdictmap(cardhand):   #converts card strings eg"ace" into 14 and "jack" into 11
  global valdictlist
  valdictlist = []
  for val in cvallist:
    valdictlist.append(valuemap[val])
  return valdictlist


def straightchecker(cardhand): # sorts card values and checks if 5 consecutive cards 
  global str8bool; str8bool = False
  
  str8vals = sorted(valdictlist)
  print(str8vals)
  mn = min(str8vals); mx = max(str8vals) #uses min and max functions to find highest and lowest value cards
  print(mx, mn)
  if mx - mn != len(str8vals):# if list == 6,4,5,7,3 then mx = 7 and mn = 3
    print("no straight")
  else:
    # test if a STRAIGHT FLUSH
    print("ALL 5 consecutive cards woooo _-_-_-_-_-_ Rank 6")
    str8bool == True



def gameround():
  alldeal(playerlist)
  for player in playerlist:
    drawdiscard(player)


def bruteforce(function, fnbool):
  while True:
    deck = [Card(v, s) for v in values for s in suites]
    alldeal(playerlist)
    for geezer in playerlist:
      function(geezer.cardhand)
      if fnbool == True:
        print("-_-_---_--_--_---__-_____-----_-------____---__----__-----/-")
        return fnbool
      else:
        continue

alldeal(playerlist)
for g in playerlist:
  print(g.cardhand)
  straightchecker(g.cardhand)
  

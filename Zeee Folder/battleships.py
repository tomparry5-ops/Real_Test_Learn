s1 = [];s2 =  [];s3 = [];s4 = [];s5  = []
feet = 30 # 30.48 cm
fathom = 6*feet # depth measurement 6ft or typical armspan water too deep --->>> unfathomable
shackle = 15*fathom #originally 12.5 now "standardised at 15"
#deploy a drone functionality that allows user to probe 2/3 coords>will tell them if ship there if so which ship /orientation


def splot():
  pass
def startchecker(g):
 pass
#    if hasattr(ship, 'health') and ship.health and ship.name and ship.length:
 #       if all(ship.health) <= 0:
  #        print(f"all ships of {player.name} ships have been Sunk")

  #def sinkchecker():# doesnt work
   # for ship in shiplist:
    #  if hasattr(ship, 'health') and ship.health and ship.name and ship.length:
     #   print(ship.health, ship.name, ship.length)
      #  if ship.health == 0:
       #   print(f"{ship.name} has taken {ship.length} strikes and has finally been sunk!")
        #else:
         # return True
def sinkchecker():
    """Prints sunk ships (health <= 0) and returns True if any sunk found."""
    sunk_any = False
    for ship in shiplist:
        if hasattr(ship, 'health') and hasattr(ship, 'name') and hasattr(ship, 'length'):
            if ship.health <= 0:
                print(f"{ship.name} has taken {ship.length} strikes and has finally been sunk!")
                sunk_any = True
    return sunk_any

def fullsink():
    """Returns True and prints when every ship in shiplist is sunk."""
    if all(getattr(s, 'health', 1) <= 0 for s in shiplist):
        print("All ships have been sunk")
        return True
    return False

def coord_checker(input_string): # checks to see if inputs are digits and soon between 1 to 10
  while True:
    coord_stringy = input(input_string)
    if coord.isdidgit():
      coord = int(coord_stringy)
      if 1<= coord <= 10:
        return coord
      else:
            print("Not a number between 1 & 10 try again")
    else:
      print("input must  be a numbe. Shall we try again")



hitlistN = []
hitlistE = []
def plotprint():
  pass
class Player:# player classs to allow opposition
  def __init__(self, name):
    self.name = name
    self.flotilla = []
    self.hitlistN = []
    self.hitlistE = []
  def  add_player_ship(self, ship):
    self.flotilla.append(ship)
class Ship:
  def __init__(self, name, length, health):
    self.name = name
    self.length = length
    self.coords = []
    self.health = health
  def __str__(self):
    return f"Vessel: {self.name}                 Length: {self.length}  "

  def shipplot(self): # seemingly working and can return coords
    north_values = []
    east_values = []
    print("the ship can be oriented North or East") #north or east descision
    orientation = input()
    if orientation.lower() in ("n", "north"): #north plot
      print("ship orientation is North. Now please enter a latitude from 1 to 10")
      print("which latitude (North/South) would you like to start ",self.name," *Note: ship will extend ",self.length,"spaces North from here") #updown plot question with length insert warning NSTART
      nstart = int(input())
      if 1<= nstart <=10:
         if nstart + self.length <= 11 :
            print("which longitude (East/West) would you like to station",self.name)
            estart = int(input())
            if 1 <=estart <= 10:
              for n in range(self.length):
                  north_values.append(nstart+n)
                  east_values.append(estart)
            else:
              print("choose a value from 1 to 10 please")
         else:
           print("your ship is too long to fit here, please try again")# >>>>>>>would you like to alter orientation?
           return True
      else:
        print("start position must be between 1 and 10 ")
    elif orientation.lower() in ("e", "east"):# East plot
        print("ship orientation is East. Now please enter a latitude from 1 to 10")
        print("which latitude (North/South) would you like to start ",self.name,"?")
        nstart = int(input())
        if 1<= nstart <=10:
          print("which longitude (East/West) would you like to station your ",self.name, " *Note: ship will extend ",self.length,"spaces East from here")
          estart = int(input())
          if 1 <=estart <= 10:
            if estart + self.length <= 11 :
              for n in range(self.length):
                east_values.append(estart+n)
                north_values.append(nstart)

            else:
               print("your ship is too long to fit here, please try again")# >>>>>>>would you like to alter orientation?
        else:
          print("choose a value from 1 to 10 please")
    else:
      print("please enter a value N, North, E or East")
    self.coords = [north_values, east_values]
def attack():
    hit = False
    print("which vertical N/S coordinate would you like to attack?")
    nsatak_stringy = input()
    print("which horizontal E/W coordinate would you like to attack?")
    ewatak_stringy = input()
    print("you are attacking coordinates ", nsatak_stringy,",", ewatak_stringy)
    nsatak = int(nsatak_stringy) #doing _stringy stuff allows to print value or use as Integer
    ewatak = int(ewatak_stringy)
    for ship in shiplist:
      if hasattr(ship, 'coords') and ship.coords: # hasattr() checks to see that ships has attributes or  values before running it so check doesnt false positive?
        if len(ship.coords[0]) == len(ship.coords[1]):
            for i in range(len(ship.coords[0])):
              if nsatak == ship.coords[0][i] and ewatak == ship.coords[1][i]:
                print(f"Ship hit at {nsatak},{ewatak} on {ship.name}!")
                hit = True
                break# breaks to next line
        if hit == True:
          hitlistN.append(nsatak)
          hitlistE.append(ewatak)
          ship.health-=1
          if len(hitlistN)>=2: # so hitlist only prints after 2nd hit
            print("you have hit  the following locations:")
            for u in range(len(hitlistN)):
              print(hitlistN[u], hitlistE[u])
          break # exits whole thing

    if hit == False:
      print("Miss!")
#have to stop people shooting same spot twice or stop health reducing if 2 coords in hitlist are the same 
s1 = Ship("Destroyer", 2, 2)
s2 = Ship("Cruiser", 3, 3)
s3 = Ship("Submarine", 3, 3)
s4 = Ship("Battleship", 4, 4)
s5 = Ship(" Aircraft Carrier", 5, 5)
shiplist = [s1,s2,s3,s4,s5]
# function to remove health from ship

print(s1.health)
s1.shipplot()
s2.shipplot()
attack()
attack()
sinkchecker()
attack()
print(s1.health)
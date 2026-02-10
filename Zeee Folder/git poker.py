import random
import time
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
#  Shuffle Deck of Cards
 
import random
 
suits = ["Spades", "Hearts", "Diamonds", "Clubs"]
values = ["Ace","2","3","4","5","6","7","8","9","10","Jack","Queen","King"]
 
deck = []
for suit in suits:
    for value in values:
        deck.append(value + " of " + suit)
 
random.shuffle(deck)
 
print("Shuffled Deck:")
for card in deck:
    print(card)
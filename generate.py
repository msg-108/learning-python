import random

#random.choice(seq)
#returns a value from given sequence with equal probability
coin = random.choice(["heads", "tails"])
print(coin)

#random.randint(a,b) 
#returns an integer from range a<=x<=b
num = random.randint(1,10)
print(num)

#random.shuffle(x)
#shiffels the values in a list in place
cards = ["king", "queen", "jack"]
random.shuffle(cards)
for card in cards:
    print(card)
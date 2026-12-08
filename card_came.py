import collections 
Card=collections.namedtuple('Card',['rank','suit'])
class FrenchDeck:
    ranks=[str(n)for n in range(2,11)]+list('JKQA')
    suits='spades diamonds clubs hearts'.split()
    def __init__(self):
        self._card=[Card(rank,suit)for suit in self.suits
                    for rank in self.ranks]
    def __len__(self):
        return len(self._card)
    def __getitem__(self,position):
        return self._card[position]
beer_card=Card('7','diamonds')
print(beer_card)
#and the output is:Card(rank='7',suit='diamonds')
deck=FrenchDeck()
print(len(deck))
#and the output is:52 
print(deck[0])#indexing 
#and the output is:Card(rank='2',suit='spades')
print(deck[-1])
#and the output is:Card(rank='A',suit='hearts')
from random import choice 
print(choice(deck))
#and the output is:Card(rank'3',suit='hearts')
print(choice(deck))
#and the output is:Card(rank='K',suit='spades')
print(choice(deck))
#and the output is:Card(rank='2',suit='clubs')
print(deck[:3])
'''
and the output is:
[Card(rank='2',suit='spades'),Card(rank='3',suit='spades'),
Card(rank='4',suit='spades')]
'''
print(deck[12::13])
'''
and the output is:
[Card(rank='A',suit='spades'),Card(rank='A',suit='diamonds'),
Card(rank='A',suit='clubs'),Card(rank='A',suit='hearts')]
'''
for card in deck:
    print(card)
'''
and the output is:
Card(rank='2',suit='spades')
Card(rank='3',suit='spades')
Card(rank='4',suit='spades')
and what it is meant with iterable 
in python
2,3,4 iterable 
'''
for card in reversed(deck):
    print(card)
'''
Card(rank='A',suit='hearts')
Card(rank='K',suit='hearts')
Card(rank='Q',suit='hearts')
'''
print(Card('Q','hearts')in deck)
#and the output is:True 
print(Card('7','beasts')in deck)
#and this what in operator does in python check exisit or not 
#and the output is:Fasle 
suit_values=dict(spades=3,hearts=2,diamonds=1,clubs=0)
def spades_high(card):
    rank_value=FrenchDeck.ranks.index(card.rank)
    return rank_value * len(suit_values)+suit_values[card.suit]
for card in sorted(deck,key=spades_high):
    print(card)
'''
and the output is:
Card(rank='2',suit='clubs')
Card(rank='2',suit='diamonds')
Card(rank='2',suit='hearts')
Card(rank='A',suit='diamonds')
Card(rank='A',suit='hearts')
Card(rank='A',suit='spades')
'''
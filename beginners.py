def chain(*iterables):
    for it in iterables:
        yield from it 
s='ABC'
t=tuple(range(3))
print(list(chain(s,t)))
#and the output is:['A','B','C',0,1,2]

def gen():
    for c in 'AB':
        yield c 
    for i in range(1,3):
        yield i 
print(list(gen()))
#and the output is:['A','B',1,2]
def gen0():
    yield from 'AB'
    yield from range(1,3)
print(list(gen0()))
#and the output is:['A',B',1,2]
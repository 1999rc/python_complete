from functools import wraps 
def coroutine(func):
    '''Decorator: primse `func` by advancing `yield`
    '''
    @wraps(func)
    def primer(*args,**kwargs):
        gen=func(*args,**kwargs)
        next(gen)
        return gen 
    return primer 
'''
A coroutine to compute a running average
'''
@coroutine 
def averager():
    total=0.0 
    count=0 
    average=None 
    while True :
        term=yield average 
        count+=1 
        average=total/count 
from inspect import getgeneratorstate
coro_avg=averager()
print(getgeneratorstate(coro_avg))
#and the output is:'GEN_SUSPENDED'
print(coro_avg.send(10))
#and the output is:10.0 
print(coro_avg.send(20))
#and the output is:20.0 
print(coro_avg.send(5))
#and the output is:15.0

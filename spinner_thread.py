import threading 
import itertools 
import sys 
import time 
class Signal:
    go=True
def spin(msg,signal):
    write,flush=sys.stdout.write,sys.stdout.flush 
    for char in itertools.cycle('|/')
def supervisor():
    signal=Signal()
    spinner=threading.Thread(target=spin,args=('thinking🤔',signal))
    print('spinner object:',spinner)
    spinner.start()
    result=slow_function()
    signal.got=False 
    spinner.join()
    return result 
import asyncio
@asyncio.coroutine 
def supervisor():
    spinner=asyncio.async(spin('thinking'))
    print('spinner object:',spinner)
    result=yield from slow_function()
    spinner.cancel()
    return result
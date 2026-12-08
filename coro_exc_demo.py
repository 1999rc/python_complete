class DemoException(Exception):
    '''An exception for the demonstration
    '''
def demo_exc_handling():
    print('-> coroutine started😎')
    while True:
        try:
            x=yield 
        except DemoException:
            print('*** DemoException handeled.Continuing....')
        else:
            print('-> coroutine recieved:{!r}'.format(x))
        raise RuntimeError('this line should never run.')
exc_coro=demo_exc_handling()
print(next(exc_coro))
#and the output is:corutine started
print(exc_coro.send(11))
#and the output is:coroutine receive:11
print(exc_coro.send(22))
#and the output is:coroutine received:22
print(exc_coro.close())
from inspect import getgeneratorstate
print(getgeneratorstate(exc_coro))
#and the output is:'GEN_CLOSED'

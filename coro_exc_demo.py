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

from collections import abs 
class FrozenJSON:
    '''
    A read only facade for navigating a JSON-like onkect
    using attribute notation
    '''
    def __new__(cls,arg):
        if isinstance(arg,abs.Mapping):
            return super().__new__(cls)
        elif isinstance(arg,abs.MutableSequence):
            return [cls(item)for item in arg]
        else:
            return arg 
    def __init__(self,mapping):
        self.__data={}
        
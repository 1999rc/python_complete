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
        for key ,value in mapping.item():
            if iskeyword(key):
                key+='_'
            self.__data[key]=value
    def __getattr__(self,name):
        if hasattr(self.__data,name):
            return getattr(self.__data,name)
        else:
            return FrozenJSON(self.__data[name])
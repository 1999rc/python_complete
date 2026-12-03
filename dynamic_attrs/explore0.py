from collections import abc


class FrozenJSON:
    def __init__(self,mapping):
        self.__data=(mapping)
    def __getattr__(self,name):
        if hasattr(self.__data,name):
            return getattr(self.__data,name)
        else:
            return FrozenJSON.build(self.__data[name])
    @classmethod
    def build(cls,obj):
        if isinstance(obj,abc.Mapping):
            return cls(obj)
        elif isinstance(obj,abc.MutableSequence):
            return [cls.build(item)for item in obj]
        else:
            return obj 
grad=FrozenJSON({'name':'Raees chishty','class':1932})
#print(grad.class)
'''
this will raise an Error:
File "<stdin>" in 1
grad.class
'''
getattr(grad,'class')
#and the output is 1932

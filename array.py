from array import array 
from random import random 
floats=array('d',(random()for i in range(10**7)))
print(floats[-1])
#and the output is:0.07802343889111107
fp=open('floats.bin','wb')
floats.tofile(fp)
fp.close()
floats2=array('d')
fp=open('floats.bin','rb')
floats2.fromfile(fp,10**7)
fp.close()
print(floats2[-1])
#and the output is:0.07802343889111107
print(floats2==floats)
#and the output is:True 

numbers=array.array('h',[-2,-1,0,1,2])
memv=memoryview(numbers)
print(len(memv))
#and the output is:5 
print(memv[0])
#and the output is:-2 
memv_oct=memv.cast('B')
print(memv_oct.tolist())
#and the output is:[254,255,255,255,0,0,1,0,2,0]
memv_oct[5]=4 
print(numbers)
#and the output is:array('h',[-2,-1,1024,1,2])

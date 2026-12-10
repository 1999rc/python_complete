l=[1,2,3]
print(id(l))
#and the output is:4311953800
l*=2 
print(l)
#and the output is:[1,2,3,1,2,3]
print(id(l))
'''
and the output is:
4311953800
id doesn't changes 
after multiplication 
'''
t=(1,2,3)
print(id(t))
#and the output is:4312681568
t*=2 
print(id(t))
'''
and the output is:
4301348296
the id completely change
the diffirence between 
tuple and list
'''
t=(1,2,[30,40])
t[2]+=[50,60]
'''
what happens next? 
choose the best answer
this will raise an Error:
Traceback (most recent call last):
 File "<stdin>",line --- in <module>
TypeError:'tuple'object does not support 
item assignment 

'''
print(t)
#and the output is:(1,2,[30,40,50,60])

fruits=['grape','raspberry','apple','banana']
print(sorted(fruits))
#and the output is:
#['apple','banana','grape','raspberry']
print(fruits)
#and the output is:
#['grape','raspberry','apple','banana']
#our main list is not change
print(sorted(fruits,reverse=True))
#and the output is:
#['raspberry','grape','banana','apple']
print(sorted(fruits,key=len))
#and the output is:
#['grape','apple','banana','raspberry']
print(sorted(fruits,key=len,reverse=True))
#and the output is:
#['raspberry','banana','grape','apple']
print(fruits)
#and the output is:
#['grape','raspberry','apple','banana']
fruits.sort()
print(fruits)
#and the output is:
#['apple','banana','grape','raspberry']

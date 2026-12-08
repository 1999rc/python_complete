names='raees'
codes=[]
for name in names:
    codes.append(ord(name))

print(codes)
#and the output is:[114, 97, 101, 101, 115]
codes=[ord(name)for name in names]
print(codes)
#and the output is:[114, 97, 101, 101, 115]
x='my precious'
dummy=[x for x in 'ABC']
print(x)
#and the output is:'C'
x='ABC'
dummy=[x for x in x]
print(x)
#and the output is:'ABC'
print(dummy)
#and the output is:[65,66,67]
beyond_ascii=[ord(s)for s in names if ord(s)>97]
print(beyond_ascii)
beyond_ascii=list(filter(lambda c:c>127,map(ord,names)))

colors=['white','black']
sizes=['s','m','l']
tshirts=[(color,size)for color in colors for size in sizes]
print(tshirts)
'''
and the output is:
[('black','s'),('black','m'),('black','l'),
('white','s'),('white','m'),('white','l')]
'''
for color in colors:
    for size in sizes:
        print((color,size))
'''
('black','s')
('black','m')
('black','l')
('white','s')
('white','m')
('whit','l')
'''
tshirts=[(color,size)for color in colors
         for size in sizes]
print(tshirts)
'''
and the output is:
[('black','s'),('white','s')
('black','m'),('white','m')
('black','l'),('white','l')]
'''
print(tuple(name)for name in names)
#and the output is:(114, 97, 101, 101, 115)
import array 
print(array.array('I',(ord(name)for name in names)))
#and this is my personal favorite🥰
for tshirts in ('%s %s'%(c,s)for c in colors for s in sizes):
    print(tshirts)
'''
and the output is:
black s 
black m 
black l 
white s 
white m 
white l 
'''
l=[10,20,30,40,50,60]
print(l[:2])
#and the output is:[10,20]
print(l[2:])
#and the output is:[30,40,50,60]
print(l[:3])
#and the output is:[10,20,30]
print(l[3:])
#and the output is:[40,50,60]
s='bicycle'
print(s[::3])
#and the output is:'bye'
print(s[::-1])
#and the output is:'elcycib'
print(s[::-2])
#and the output is:'eccb'

invoice='''
0.....6..................40.....52.....
1909 Pimorin PiBrella       $17.50 3  $52.50
1489 6mm Tactile Switch x20  $4.95 2  $9.90
1510 Panvise Jr.-PV-201     $28.00 1  $28.00
1601 PiTFT Mini Kit 320x240 $34.95 1  $34.95
'''
sku=slice(0,6)
description=slice(6,40)
unit_price=slice(40,52)
quantity=slice(52,55)
item_total=slice(55,None)
line_items=invoice.split('\n')[2:]
for item in line_items:
    print(item[unit_price],item,description)
'''
and the output is:
$17.50 Pimorni PiBrella 
 $4.95 6mm Tactile Switch x20 
$28.00 Panavise Jr.-PV-201 
$34.95 PiTFT Mini Kit 320x240
'''

l=list(range(10))
print(l)
#and the output is:[0,1,2,3,4,5,6,7,8,9]
l[2:5]=[20,30]
print(l)
#and the output is:[0,1,20,30,5,6,7,8,9]
del l[5:7]
print(l)
#and the output is:[0,1,20,30,5,8,9]
l[3::2]=[11,22]
print(l)
#and the output is:[0,1,20,11,5,22,9]
l[2:5]=100
'''
this will raise an Error:
Traceback (most recent call last):
 File "<stdin>",line 53, in <module>
TypeError:can only asign an iterable 
'''
#instead do this 
l[2:5]=[100]
#and the output is:[0,1,100,22,9]

board=[['_']*3 for i in range(3)]
print(board)
'''
and the output is:
[['_','_','_'],['_','_','_'],['_','_','_']]
'''
board[1][2]='x'
print(board)
#and the output is:
'''
[['_','_','_'],['_','_','x'],['_','_','_']]
'''
weird_board=[['_']*3]*3 
print(weird_board)
'''
and the output is:
[['_','_','_'],['_','_','_'],['_','_','_']]
'''
weird_board[1][2]='x'
print(weird_board)
'''
and the output is:
[['_','_','x'],['_','_','x'],['_','_','x']]
'''
row=['_']*3 
board=[]
for i in range(3):
    board.append(row)

board=[]
for i in range(3):
    row=['_']*3 
    board.append(row)
print(board)
'''
and the output is:
[['_','_','_'],['_','_','_'],['_','_','_']]
'''
board[2][0]='x'
print(board)
'''
and the output is:
[['_','_','_'],['_','_','_'],['x','_','_']]
'''
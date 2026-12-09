lax_coordinates=(33.9425,-118.40056)
city,year,pop,chg,area=('tokyo',2003,32450,0.66,8014)
travelers_ids=[('usa','31195855'),('bra','ce342567'),
               ('esp','xda205856')]
for passport in travelers_ids:
    print('%s/%s'%passport)
'''
and the output is:
bra/ce342567
esp/xda205856
usa/31195855
'''
for country,_ in travelers_ids:
    print(country)
'''
and the output is:
usa 
bra 
esp 
'''
lattitude,longitude=lax_coordinates#tuple unpacking 
print(lattitude)
#and the output is:33.9425 
print(longitude)
#and the output is:-118.408056
print(divmod(20,8))
#and the output is:(2,4)
t=(20,8)
print(divmod(*t))
#and the output is:(2,4)
quotient,remainder=divmod(*t)
print(quotient,remainder)
#and the output is:(2,4)
a,b,*rest=range(5)
print(a,b,rest)
#and the output is:(0,1,[2,3,4])
a,b,*rest=range(3)
print(a,b,rest)
#and the output is:(0,1,[2])
a,b,*rest=range(2)
print(a,b,rest)
#and the output is:(0,1,[])
a,*body,c,d=range(5)
print(a,body,c,d)
#and the output is:(0,[1,2],3,4)
*head,b,c,d=range(5)
print(head,b,c,d)
#and the output is:([0,1],2,3,4)

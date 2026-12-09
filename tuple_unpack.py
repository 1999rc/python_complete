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

metro_areas=[
    ('tokyo','jp',36.933,(35.689722,139.691667)),
    ('delhi','in',21.935,(28.613889,77.208889)),
    ('mexico city','mx',20.142,(19.433333,-99.133333)),
    ('new york-newark','us',20.104,(40.808611,-74.020386)),
    ('sao paulo','br',19.649,(-23.547778,-46.635833)),
]
print('{:15} | {:^9} | {:^9}'.format('','lat','long'))
fmt='{:15} | {:9.4f} | {:9.4f}'
for name,cc,pop,(lattitude,longitude)in metro_areas:
    if longitude <=0:
        print(fmt.format(name,lattitude,longitude))
'''
and the output is:
                | lat.     |  long.
maxico city     | 19.4333  |-99.1333
new york-newark | 40.8086  | -74.0204
sao paulo       | -23.5478 | -46.6358'''

from collections import namedtuple 
City=namedtuple('City','name country population coordinates')
tokyo=City('tokyo','jp',36.933,(35.689722,139.691667))
print(tokyo)
'''
and the output is:
City(name='tokyo',country='jp',
population=36.933,
coordinates=(35.689722,139.691667))
'''
print(tokyo.population)
#and the output is:36.933 
print(tokyo.coordinates)
#and the output is:(35.689722,139.691667)
print(tokyo[1])
#and the output is:'jp'
print(City._fields)
#and the output is:('name','country','population',coordinates')
LatLong=namedtuple('LatLong','lat long')
delhi_data=('delhi ncr','in',21.935,LatLong(28.613889,77.208889))
delhi=City._make(delhi_data)
print(delhi._asdict())
'''
and the output is:
OrderedDict([('name','delhi ncr'),
('country','in'),
('population',21.935),
('coordinates',LatLong
(lat=28.613889,long=77.208889))])
'''
for key,value in delhi._asdict().items():
    print(key+ ':',value)

'''
and the output is:
name:delhi ncr 
country:in 
population:21.935 
coordinates:LatLong(lat=28.613889,long=77.208889)
'''

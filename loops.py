

massive = [{
    'name': 'apple',
    'price': 90
},
{
    'name': 'orange',
    'price': 200
},
]

discount = 33

for i in massive:
    if(i['price'] < 100):
        print('no discount')
    else:
        print("price with discount:", i['price'] - (i['price'] * discount // 100))

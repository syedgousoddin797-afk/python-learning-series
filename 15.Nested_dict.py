#nested dictionary

d={'name':'john','age':24,'skill':'python'}

for key in d:
    print(key,'->',d[key])

print('--------------------------')

box={
    'pen':{
            'name':'Renynolds',
            'cost':25,
            },
     'eraser':{
             'name':'Apsara',
             'cost':5,
             },
     'scale':{
             'name':'Doms',
             'cost':20
             }
    }

print(box)
print(len(box))

print(box['pen'])
print(box.get('pen'))#get(keyname)

for item in box:
    if box[item]['cost'] >10: #conditional if block
        print(item, '->',box[item]['name'],'->',box[item]['cost'])

#try the same using get method 

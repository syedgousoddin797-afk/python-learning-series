#List_of_dict

l=[
    {
     'name':'Raju',
     'age':34,
     'salary':35000
    },
    {
    'name':'Akhil',
     'age':39,
     'salary':21000
    },
    {
     'name':'nikhitha',
     'age':31,
     'salary':60000
    }
]
#print(len(l))
'''
print(l[0]['name'])
print(l[0].get('name'))#using get method
print(l[1])
print(l[2])
'''

#for inner_dict in l:
#   print(inner_dict['name'])


for inner_dict in l:
    if inner_dict['salary'] < 50000:
        print(inner_dict['name'])

'''
List of dictionary -> mainly used in JSON(JavaScript Object Notation when dealing with API's
where in inner dictionary represents on record
'''

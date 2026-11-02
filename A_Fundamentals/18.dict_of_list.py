'''
Uded in API or in Dataframe in pandas
'''




d={'name':['Raju','Akhil','Nikitha'],
   'age':[34,39,31],
   'salary':[35000,21000,79000]
   }

print(d['salary'])

for name in d['name']:
    print(name)

for age in d['age']:
    print(age)

for salary in d['salary']:
    print(salary)

for key in d.keys():
    print(key)
    
for value in d.values():
    print(value[2], end=' ')



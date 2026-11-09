#DICTIONARY

#it is a collection of key value pairs which is enclosed between flower braceses
#the default value of dictionary is empty flower braces
#It is mutable
#insetion order is maintained
#it does not support indexing, but through keys we can access the values
#key must be unique and immutable datatype
#value can be any datatype


#empty dictionary
#1
ed1={}
print(ed1)
print(type(ed1))
print(len(ed1))

#2
ed2=dict()
print(ed2)
print(type(ed2))
print(len(ed2))


print("+++++++++++++++++++++++++++++++++++++++++")

fd={10:1902,2.2:7.90,4:400}
print(fd)
print(type(fd))

#insetion order is maintained
#keys cannot be ducplicated but values can be duplicated
#It is mutable
#access a value
#print(ref[key])

print(fd[2.2])#key based access using subscript
#print(fd[0])
#key based access


#rewriting /updating the value based on key

fd[10]=1000
print(fd)

fd[30]=350#if u give a new key and value , a new item is add
print(fd)


#methods of dict

#1.get(key)->returns the corresponding value for that key, if key is not present its return none 
value = fd.get(4)
print(value)

print('--------')
#2.setdefault(key,value) #->The setdefault() method returns the value of the item with the specified key.
fd.setdefault(111)  #If the key does not exist, insert it as a new key, with the specified value, see example below, the return value will be the specified value.
fd.setdefault(66,9000)
print(fd)

#3.pop(key)
val=fd.pop(10)
print(val)
print(fd)

#4.key()=> returns a view object that displays a list of all keys in the dictionary
'''
view object -> dynamic read only object thats the dic keys, values,items WITHOUT copying them
'''
keys_view=fd.keys() #it doesn't take any parameter
print(keys_view)

#5.values()=> returns a view object that displays a list of all values in the dictionary
'''
view object -> dynamic read only object thats the dic keys, values,items WITHOUT copying them
'''
values_view=fd.values()
print(values_view)

#6.item() => returns a view object that displays the items in tuple

items_view=fd.items()
print(items_view)

#7.clear() => removes all items from a dict

fd.clear()
print(fd)

#8.update(dict)> adds items of 1 dict into another dict
d1={1:100,2:200,3:300}
d2={4:400,5:500}

d1.update(d2)
print(d1)

#we can Add only immutable as keys in dictionary


#d3={1:100,2:200,3:300}
#d3.update({4:2400,5:209423,6:20943})
#print(d3)



























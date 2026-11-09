#SET

#it is an unorder and non-duplicate collection homogenous and heterogeous value
#which enclosed between the flower braces{}
#As set follows random memory Allocation indexing is not possible
#mutable
#Insertion order NOT Maintained
#Duplicates are NOT allowed
#print(fs[0]) NOT indexBased

es = set() #empty set creation

print(es)
print(type(es))
print(len(es)) #because its empty, length of set is 0

print("===================================")

fs={10,1.2,49.7,5+7j}
print(fs) 


#methods of set()

#1.add()
es.add(100)
print(es)
es.add(112)
print(es)
es.add(654)
print(es)

print("===================================")

#2.pop()
re1=fs.pop() #it remove the random element from the set 
print(re1)

#3.remove(member)
fs.remove(49.7) # If the item to remove does not exist, remove() will raise an error.
print(fs)

#4.discard(member) #If the item to remove does not exist, discard() will NOT raise an error.
fs.discard(234)
print(fs)

#5.update(other_Set) #
fs.update(es)#adds 1 set elements into another set
print(fs)

print("===================================")

s1={10,20,30}
s2={10,20,30,40,50}

#6.issubset(other_set)
b1=s1.issubset(s2)#The issubset() method returns True if all items in the set exists in the specified set, otherwise it returns False
print(b1)

#7.issuperset(other_set)
b2=s2.issuperset(s1)#The issuperset() method returns True if all items in the specified set exists in the original set, otherwise it returns False.
print(b2)

#8.union(other_set)
b3=s1.union(s2) #returns a new set having unique element from both sets
print(b3)


#9.intersection(other_set)
b4=s1.intersection(s2) #returns a new set having common element from both sets
print(b4)

#10.difference(other_set)
b5=s2.difference(s1)#returns a new set having only the elements of one set but not present in other set
print(b5)

b6=s1.difference(s2)
print(b6)

#11.isdisjoint(other_set)
b7=s1.isdisjoint(s2)#checks if there is NO common elements btw 2 sets
print(b7)

#12.clear()
s3={23,43,23}
print(s3)
s3.clear()
print(len(s3))




























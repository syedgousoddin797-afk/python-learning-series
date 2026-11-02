'''
#Indexing we can access 1 element

#slicing-> extracting a part/portion/chunk from a sequence
          # it returns the part/portion/chunk of same datatype

#slicing is used only with 'index based ordered sequences'
#-->list,tuple,string

#slicing is done throw slice operator : inside []
'''
#SYNTAX:-   Sequence[startIndex:endIndex:step]

#startIndex-> index from where slicing starts(INCLUSIVE)
            #-> defaultvalue=0
#stopIndex-> index where slicing Stops(EXCLUSIVE)
            #-> defaultvalue=len(sequence)
#step-> how much to move After each element,
            #defaultvalue=1

l=[10,20,30,40,50,60,70,80]

sl=l[0:3:1]
print(sl)

sl=l[0:4:1]
print(sl)

sl=l[3:7:1]
print(sl)

print(l[0:7:3])
print(l[:7:3])
print(l[::3])


print(l[6:3:-1])

s = 'aryabhatta'

s2=s[::]#len(s)
print(s2)





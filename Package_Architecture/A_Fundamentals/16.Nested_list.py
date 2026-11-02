#Nested Collection->Collection that contains another collection inside it
'''
!)nested list(list of list)
2)nested dictionary(dictionary inside dictionary)
3)List of Dictionary
4)Dictionary of List
'''

'''
#list
l1 = [[10,20,30],[40,50,60],[70,80,90]]
#l = l1[-1][0]
#print(l)

for i in l1:              #for inner_list in l1:    
    for j in i:                #for ele in inner_list:
        print(j, end=' ')           #print(ele)
'''

person_list=[['ajay',23,'python'],['ben',45,'cloud'],['chad',12,'arduino']]

for i in person_list:
    if i[1] < 25:
           print(i[0], '->', i[2])

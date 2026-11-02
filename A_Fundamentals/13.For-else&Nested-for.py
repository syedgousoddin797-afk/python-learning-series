#For-else
#-> After completing a loop, if you want a block of code to be executed,
#But the same block of code will not be executed when we encounter
#break statement during loop statement
'''
1)if loops normally completes without break -> else block will execute
2)if loops ends because of break statement -> else block won't execute
'''
'''
for i in range(5):
    if i==3:
        break
    print('hello')
else:
    print('printed hello 5 times')
print('end')

'''

'''
1)there is a list of rollno and search for 23 rollno, of not found,
print 'specified roll no not found', if found print specified number found
and exit the loop immediately

for else
'''
'''
roll_num_list = [12,23,45,56,78,99]

for roll in roll_num_list:
    if roll == 23:
        print(roll, 'found in the list')
        break
else:
    print('specified number not found in the list')
   '''

#------------------------------------------------------------

#2.Nested For Loop -> a loop placed inside another for loop
'''
1)when outer for loop runs once-> the inner forloop completes entirely
2)helps u to get all combinations(compare elements) from 2 groups
'''
#Example:
'''
            for i in range(5,6):
                for j in range(1, 11):
                    print(f'{i}*{j}={i*j}')#out=> 5*1=5 ot 5*10=50
'''
l1 = ['dosa', 'idli', 'pongal']
l2 = ['chutni', 'sambhar', 'pickle']

for meal in l1:
    for sides in l2:
        print(f'{meal}->{sides}')

























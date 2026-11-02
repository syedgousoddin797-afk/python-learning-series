#1.Second Largest Number List me se second largest number nikalo without using sort().
'''
l = [1,2,6,7,3,4,5]

firstlargest = l[0]
for i in l:
    if i>firstlargest:
        firstlargest = i
secondlargest = l[0]
for j in l:
    if j>secondlargest and j<firstlargest:
        secondlargest = j
print(secondlargest)
'''

#2.Remove Duplicates List se duplicates remove karo, lekin original order maintain rehna chahiye.
'''
nums = [4, 2, 4, 1, 2, 5, 1]
# Output: [4, 2, 1, 5]
num = []

for i in nums:
    if i not in num:
        num.append(i)
print(num)
'''

#3.Frequency Counter Ek list me har element kitni baar aaya hai, dictionary me store karo.
'''
s='Frequency Counter Ek list me har element kitni baar aaya hai, dictionary me store karo'

dic = {}

for i in s:
    count = 0
    for j in s:
        if i == j:
            count += 1
    if i not in dic:
        dic[i] = count
print(dic)
'''

#4.Find Missing Number
'''
nums = [1, 2, 3, 5, 6, 7]
    # Output: 4

for i in range(1, len(nums)+2):
    if i not in nums:
        print(i)
'''

#5.Rotate List
nums = [1, 2, 3, 4, 5]
k = 2
# Output: [4, 5, 1, 2, 3]
num = nums[-k::] + nums[0:-k:] 
print(num)
































































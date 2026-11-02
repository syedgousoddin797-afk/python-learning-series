#GENERATOR
'''
-Generator is a function that is used to create a sequence of elements using the 'yield' keyword.
-If a user-defined function contains atleast one `yield` keyword, then that function becomes a generator function
-Generators generates values one-by-one (not all at once').

=>Generator object is created ONLY ONCE, When the 'function containing YIELD keyword' is called.
=>Each yield returns ONE value,When the 'function containing YIELD keyword' is called.
=>(a) Generator Function (using `yield`)

"When python executes yields"
->it will returns the yielded value to the caller
->it PAUSES the function(remebers the var and next line)
->when we call next() again, It resumes immediately after yield

#DIFFERENCE BETWEEN _YIELD_ AND _RETURN_ KEYWORD

# ==============================================================================|
# Feature               | return                     | yield                    |
# ==============================================================================|
# Function type         | normal function            | generator function       |
# ------------------------------------------------------------------------------|
# How many values?      | Only one                  | "yield gives one value per|
#                       |                           | execution, but a generator|
#                       |                           | can contain multiple yield|
#                       |                           | statements, so it produces|
#                       |                           | many values one by one."  |
# ------------------------------------------------------------------------------|
# Memory usage          | High (stores everything)  | Low (no storage, lazy)    |
# ------------------------------------------------------------------------------|
# Function stops?       | YES - function ends       | NO - function pauses &    |
#                       | immediately               | resumes                   |
# ------------------------------------------------------------------------------|
# When called           | returns final result      | returns a generator object|
# ------------------------------------------------------------------------------|
# Execution             | executes completely       | runs step-by-step         |
# ------------------------------------------------------------------------------|
# Used for              | final output              | streams, large data,      |
#                       |                           | sequences                 |
# ===============================================================================
'''
print('--------------------------------')
'''
def demo(): #generator-> using yield
    yield 10 #pause->resume
    print('2nd time')
    yield 20
    print('3rd time')
    yield 30

gen_obj = demo()#if retruns generator object -> is also an iterator
print(list(gen_obj))
'''
'''
print(next(gen_obj))
print(next(gen_obj))
print(next(gen_obj))
'''
'''
def obtain_num():
    l=[1,2,3,4,5]
    for ele in l:
        yield ele #return
#the moment it encounter return -> the control exits the the function the loop will restart we call it again
gen_obj=obtain_num()#is also an iterator

print(next(gen_obj))
print(next(gen_obj))
print(next(gen_obj))
print(next(gen_obj))
print(next(gen_obj))
'''

def obtain_num():
    l=[1,2,3,4,5]
    value=1
    yield value #1
    value+=1
    yield value #2
    value+=2
    yield value #4
    value+=3
    yield value #7

    return 'Its Done Bro'#this does NOT print anything -> only STOPS the generator,
                         #BUT its CANNOT returns any other value

#the moment it encounters return -> the control exits the function
    
gen_obj=obtain_num()#is also an iterator
'''
print(next(gen_obj))
print(next(gen_obj))
print(next(gen_obj))
print(next(gen_obj))
'''

for i in gen_obj:
    print(i)










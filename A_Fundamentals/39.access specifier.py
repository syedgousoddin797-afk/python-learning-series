#Access Specifiers
'''
-> it specifies the visibility/Accessibility of a member in a class
-> the Entire access specifiers is meaningful ONLY inside class becoz
            ->class are about encapsulation(Bundling data and methods together)
            ->they decide which parts of class should be Exposed outside and which should stay hidden

2Types Access specifiers

1)public   2)private

1)public -> Any variable or any method which is declared inside a class
         ->It can be Accessed From ANYWHERE
         ->NO Need to use any underscores coz it can be defined normally


2)private -> Any variable or any method which is declared inside a class BUT with 2 LEADING underscores

        SYNTAX: __membername

        ->It cannot be accessed directly from OUTSIDE, but it can be accessed from inside the class



Advantage of private member
-> protect sensitive data
-> prevent accidental /unwanted modification
-> code will be reusable
-> it prepares for the base for encapsulation

class Student:
    #! approach 1
    school_name = 'cambrige' #class variable defined inside the class
    register_number = 12 #class variable defined inside the class

print(Student.school_name); #accessing the variable using the ClassName followed by dot notation. variableName
print(Student.register_number);

#! approach 2
Student.fees = 5000 #creating the variable outside the Class using ClassName followed by dot notation. NewVariableName or Adding
Student.Princi = 'vally'

print(Student.fees);
print(Student.Princi);

Student.fees = 100000 #! modifying the existing fees the using the ClassName followed by dot notation varName = New value
print(Student.fees);

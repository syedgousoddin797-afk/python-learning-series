class Student:
    fees = 50000

s1=Student()
print(s1)
#defining the InstanceVariable using the InstanceReference.var=value

s1.name = "Gousuddin"#iv
s1.marks = 100 #iv
s1.age = 23 #iv
s1.height = 5.6 #iv

 #accessing iv
print(s1.name)
print(s1.marks)
print(s1.age)
print(s1.height)
print(s1.fees)

s2 = Student()
s2.name = "Imran"#iv
s2.marks = 95 #iv
s2.age = 22 #iv
s2.height = 5.5 #iv

 #accessing iv
print(s2.name)
print(s2.marks)
print(s2.age)
print(s2.height)
print(s2.fees)

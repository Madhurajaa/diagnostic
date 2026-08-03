#to find total,average and grade of the given marks 
f=open("marks.txt")
print()
f.close()
Student1 = 'Anitha'
S1marks = [78,85,92]
Student2 = 'Bhavani'
S2marks = [45,52,38]
Student3 = 'Chitra'
S3marks = [88,91,79]
Student4 ='Deepa'
S4marks = [60,55,71]
Student5 = 'Esther'
S5marks = [95,98,89]
Student6 = 'Farida'
S6marks = [32,41,29]
t1 = (sum(S1marks))
average=(len(S1marks))
n1 = (sum(S1marks)/average)
t2 = (sum(S2marks))
average=(len(S2marks))
n2 = (sum(S2marks)/average)
t3 = (sum(S3marks))
average=(len(S3marks))
n3 =(sum(S3marks)/average)
t4 = (sum(S4marks))
average=(len(S4marks))
n4 = (sum(S4marks)/average)
t5 = (sum(S5marks))
average=(len(S5marks))
n5 =(sum(S5marks)/average)
t6 =(sum(S6marks))
average=(len(S6marks))
n6=(sum(S6marks)/average)

#Calculating 
print(Student1,t1,n1)
Marks = n1
if  Marks>=85:
    print("your grade is A")
elif Marks>=75:
    print("your grade is B")
elif Marks>=50:
    print("your grade is C")
else:
    print("your grade is F") 


print(Student2,t2,n2)
Marks =n2
if Marks>=85:
    print("your grade is A")
elif Marks>=75:
    print("your grade is B")
elif Marks>=50:
    print("your grade is C")
else:
    print("your grade is F") 
    
print(Student3,t3,n3)
Marks =n3
if Marks>=85:
    print("your grade is A")
elif Marks>=75:
    print("your grade is B")
elif Marks>=50:
    print("your grade is C")
else:
    print("your grade is F") 


print(Student4,t4,n4)
Marks =n4
if Marks>=85:
    print("your grade is A")
elif Marks>=75:
    print("your grade is B")
elif Marks>=50:
    print("your grade is C")
else:
    print("your grade is F") 


print(Student5,t5,n5)
Marks =n5
if Marks>=85:
    print("your grade is A")
elif Marks>=75:
    print("your grade is B")
elif Marks>=50:
    print("your grade is C")
else:
    print("your grade is F") 

print(Student6,t6,n6)
Marks =n6
if Marks>=85:
    print("your grade is A")
elif Marks>=75:
    print("your grade is B")
elif Marks>=50:
    print("your grade is C")
else:
    print("your grade is F") 

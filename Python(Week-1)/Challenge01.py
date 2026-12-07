name= input('Enter your name : ')
age=input('Enter your age: ')
bio_mark=int(input('Enter marks for Biology: '))
math_mark=int(input('Enter marks for Math: '))
physics_mark=int(input('Enter marks for Physics: '))

total_marks= (bio_mark+math_mark+physics_mark)

average_marks= (total_marks/3) 
grade=''

if average_marks>=80 : 
    grade='A+'
elif average_marks>=70: 
    grade='A'
elif average_marks >= 60 : 
    grade='B'
elif average_marks>=50: 
    grade='C'
elif average_marks >=40: 
    grade='D'
else: 
    grade='F'


if grade=='F':
    status='Fail'
else : 
    status='Pass'



print(f'Welcome, {name} . Age= {age}\nYour total marks is {total_marks}. \nAvarage Mark is = {average_marks:.2f} \nYou are {status} with the grade of {grade}' )
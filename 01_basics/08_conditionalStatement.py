#Relational Operator(<,<=,>,>=,==,!=) they give boolean result
# a=10
# b=20
# print(a<b,a<=b,a==b,a!=b,a>b,a>=b,)

#Conditional Statements(if,else,else if)

#Q.check a number is positive or negative
# a=int(input('Enter a number:'))
# if a>=0 :
#     print('Positive')
# else:
#     print('Negative')

# Control flow
# Compound conditional statement
# a=5
# b=7
# c=3
# print(a>b and a>c)
# print(a>b or a>c)

# a=8
# print(a>0 and a<10) #True
# print(not a==8)     #False

# CHALLENGES USING CONDITIONAL STATEMENT
# 1.Odd or Even
# num=int(input('Enter a number: '))
# if num%2==0:
#     print(num ,"is Even")
# else:
#     print(num,"is Odd")
#
# Q. Eligible to Vote
# age=int(input("Enter your age: "))

# Age check for work
# age=int(input("Enter your age: "))
# if age>=18 and age<=60:
#     print("Eligible to Work")
# else:
#     print("not Eligible to work")

# Q. Valid marks
# marks=int(input("Enter marks:"))
# if marks>=0 and marks<=100:
#     print("Valid Marks")
# else:
#     print("Invalid Marks")
# Q. Gender Check
# gender=input('Enter your gender:')
# if gender=='m' or gender=='M':
#     print('Male')
# else:
#     print('Female')
#
# Q. WAP to check Vovels or Consonants
# letter=input("Enter a letter :")
# if letter=="a" or letter=="e" or letter=="i" or letter=="o" or letter=="u":
#     print(letter,"letter is a Vovels")
# else:
#     print(letter ,"is a Consonants")

# Exam Result
maths=int(input('Enter the maths number:'))
physics=int(input('Enter the physics number:'))
chemistry=int(input('Enter the chemistry number:'))
if maths>=45 and physics>=45 and chemistry>=45:
    print('Passed')
else:
    print('Failed')

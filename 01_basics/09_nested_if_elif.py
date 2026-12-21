#nested if and elif
#1.Wap to check Temperature
# temp=float(input('Enter temperature: '))
# if temp == 25:
#     print('Normal')
# else:
#     if temp<25:
#         print('Cold')
#     else:
#         print('Hot')

# 2.Wap to generate Discounted Bill
# amount=int(input('Enter amount:'))
# if amount <1000:
#     total=amount-amount*0.10 #10% discount
# elif amount >=1000 and amount<5000:
#     total=amount-amount*0.15 #15% discount
# elif amount >=5000 and amount<10000:
#     total=amount-amount*0.20 # 20% discount
# else:
#     total=amount-amount*0.25 # 25% discount
#     print("Total amount to Pay:",total)

#Wap to find Month number to Name.
# monthNo=int(input('Enter month number: '))
# if monthNo==0:
#     print('January')
# elif monthNo==1:
#     print('February')
# elif monthNo==2:
#     print('March')
# elif monthNo==3:
#     print('April')
# elif monthNo==4:
#     print('May')
# elif monthNo==5:
#     print('June')
# elif monthNo==6:
#     print('July')
# elif monthNo==7:
#         print('August')
# elif monthNo==8:
#     print('September')
# elif monthNo==9:
#     print('October')
# elif monthNo==10:
#     print('November')
# elif monthNo==11:
#     print('December')
# else:
#     print('Invalid month number.')

# Wap to find Day number to name.
# Day_num=int(input('Enter Day number: '))
# if Day_num==0:
#  print('Monday')
# elif Day_num==1:
#     print('Tuesday')
# elif Day_num==2:
#     print('Wednesday')
# elif Day_num==3:
#     print('Thursday')
# elif Day_num==4:
#     print('Friday')
# elif Day_num==5:
#         print('Saturday')
# elif Day_num==6:
#         print('Sunday')
# else:
#     print('Invalid day number.')

#Wap to find Digits in words
# digit=int(input('Enter a digit:'))
# if digit ==0:
#     print('Zero')
# elif digit ==1:
#         print('One')
# elif digit ==2:
#         print('Two')
# elif digit ==3:
#         print('Three')
# elif digit ==4:
#         print('Four')
# elif digit ==5:
#         print('Five')
# elif digit ==6:
#     print('Six')
# elif digit ==7:
#         print('Seven')
# elif digit ==8:
#         print('Eight')
# elif digit ==9:
#         print('Nine')
# else:
#     print('Not a single digit number')

# Wap to check Leap year or not
year = int(input('Enter a year: '))
if year%100==0:
    if year%400==0 :
        print('Leap year')
    else:
        print('Not leap year')
elif year%4==0:
        print('Leap year')
else:
    print('Not a leap year')

